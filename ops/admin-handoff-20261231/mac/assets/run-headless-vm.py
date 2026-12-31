#!/usr/bin/env python3
"""Run the canonical Telar Ubuntu VM headless with UTM's bundled QEMU engine.

No UTM GUI / WindowServer / logged-in session is required. A lock prevents
duplicate wrapper starts; QMP is used for a graceful guest stop on SIGTERM.
A second guard refuses to open a disk already referenced by a QEMU/UTM process.
"""
import argparse
import errno
import fcntl
import json
import os
import signal
import socket
import subprocess
import sys
import time

HOME = os.environ.get("HOME", "/Users/quy")
ROOT = os.path.join(HOME, "telar-mac-agent")
UTM_APP = "/Applications/UTM.app"
QEMU_DYLIB = os.path.join(
    UTM_APP, "Contents/Frameworks/qemu-x86_64-softmmu.framework/Versions/A/qemu-x86_64-softmmu"
)
QEMU_LIB = os.path.join(
    HOME, "Library/Containers/com.utmapp.UTM/Data/Library/Caches/qemu"
)
EFI_CODE = os.path.join(QEMU_LIB, "edk2-x86_64-code.fd")
DEFAULT_BUNDLE = os.path.join(
    HOME,
    "Library/Containers/com.utmapp.UTM/Data/Documents/telar-private-ci-backup-2026-12-20.utm",
)
DEFAULT_DISK_NAME = "910302A1-5156-4009-8F3A-A4E8F5FE8038.qcow2"
DEFAULT_UUID = "6C3BA266-006F-4B42-83DC-1971C73E2E60"
DEFAULT_MAC = "FA:7E:15:72:45:93"
LAUNCHER = os.path.join(ROOT, "tools/qemu-headless-launcher")
STATE_DIR = os.path.join(ROOT, "run")
LOG_DIR = os.path.join(ROOT, "logs")
MAIN_LOG = os.path.join(LOG_DIR, "headless-vm.log")
QEMU_LOG = os.path.join(LOG_DIR, "headless-vm-qemu.log")
QEMU_DEBUG = os.path.join(LOG_DIR, "headless-vm-qemu-debug.log")
SERIAL_LOG = os.path.join(LOG_DIR, "headless-vm-serial.log")


def utc():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def log(msg):
    line = "%s %s\n" % (utc(), msg)
    print(line, end="", flush=True)
    try:
        with open(MAIN_LOG, "a") as f:
            f.write(line)
    except OSError:
        pass


def pgrep_utm():
    try:
        out = subprocess.check_output(["/usr/bin/pgrep", "-f", "^/Applications/UTM\\.app/Contents/MacOS/UTM( |$)"], text=True)
        return [int(x) for x in out.split() if x.strip()]
    except subprocess.CalledProcessError:
        return []


def disk_user_pids(disk):
    target = os.path.realpath(disk)
    try:
        out = subprocess.check_output(["/bin/ps", "-axo", "pid=,args="], text=True, errors="replace")
    except Exception:
        return []
    pids = []
    for line in out.splitlines():
        line = line.strip()
        if not line:
            continue
        pid_s, _, args = line.partition(" ")
        if not pid_s.isdigit():
            continue
        pid = int(pid_s)
        if pid == os.getpid():
            continue
        low = args.lower()
        if target in args and ("qemu" in low or "utm" in low):
            pids.append(pid)
    return pids


def qmp_send(sock_path, commands, timeout=4.0):
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.settimeout(timeout)
    try:
        s.connect(sock_path)
    except OSError:
        s.close()
        return None
    f = s.makefile("rwb", buffering=0)
    try:
        greeting = f.readline()
        if not greeting:
            return None
        f.write(json.dumps({"execute": "qmp_capabilities"}).encode() + b"\n")
        cap_reply = f.readline()
        if not cap_reply:
            return None
        reply = None
        for cmd in commands:
            f.write(json.dumps({"execute": cmd}).encode() + b"\n")
            reply = f.readline()
        return reply
    except Exception:
        return None
    finally:
        try:
            f.close()
        except Exception:
            pass
        s.close()


def graceful_stop(proc, qmp_sock, wait_seconds=105):
    sent_powerdown = False
    deadline = time.time() + wait_seconds
    if os.path.exists(qmp_sock):
        for _ in range(10):
            if qmp_send(qmp_sock, ["system_powerdown"]) is not None:
                sent_powerdown = True
                break
            if proc.poll() is not None:
                return proc.returncode
            time.sleep(1)
    if sent_powerdown:
        log("QMP system_powerdown sent; waiting for guest stop")
        while time.time() < deadline and proc.poll() is None:
            time.sleep(1)
    if proc.poll() is None:
        if os.path.exists(qmp_sock):
            qmp_send(qmp_sock, ["quit"], timeout=2.0)
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                pass
    if proc.poll() is None:
        log("QEMU did not exit cleanly; sending SIGTERM")
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            log("QEMU still running; sending SIGKILL")
            proc.kill()
            proc.wait(timeout=5)
    return proc.returncode


def main():
    os.umask(0o077)
    p = argparse.ArgumentParser()
    p.add_argument("--bundle", default=DEFAULT_BUNDLE)
    p.add_argument("--disk", default="")
    p.add_argument("--efi-vars", default="")
    p.add_argument("--name", default="TelarPrivateCI")
    p.add_argument("--uuid", default=DEFAULT_UUID)
    p.add_argument("--mac", default=DEFAULT_MAC)
    p.add_argument("--hostfwd", default="tcp:127.0.0.1:2222-:22")
    p.add_argument("--state-dir", default=STATE_DIR)
    p.add_argument("--log-dir", default=LOG_DIR)
    # Default 4 vCPUs matches the host's 4 physical cores (8 threads) and
    # avoids over-provisioning all 8 logical CPUs; override in the plist if needed.
    p.add_argument("--cpus", type=int, default=4)
    p.add_argument("--memory-mb", type=int, default=4096)
    p.add_argument("--allow-utm", action="store_true")
    p.add_argument("--allow-existing-disk-user", action="store_true")
    args = p.parse_args()

    if args.cpus not in (2, 4, 6, 8):
        log("ERROR --cpus must be one of 2,4,6,8")
        return 2
    if args.memory_mb < 2048 or args.memory_mb > 8192 or args.memory_mb % 512 != 0:
        log("ERROR --memory-mb must be 2048..8192 in 512 MiB increments")
        return 2

    global MAIN_LOG, QEMU_LOG, QEMU_DEBUG, SERIAL_LOG
    os.makedirs(args.state_dir, mode=0o700, exist_ok=True)
    os.chmod(args.state_dir, 0o700)
    os.makedirs(args.log_dir, exist_ok=True)
    MAIN_LOG = os.path.join(args.log_dir, "headless-vm.log")
    QEMU_LOG = os.path.join(args.log_dir, "headless-vm-qemu.log")
    QEMU_DEBUG = os.path.join(args.log_dir, "headless-vm-qemu-debug.log")
    SERIAL_LOG = os.path.join(args.log_dir, "headless-vm-serial.log")
    qmp_sock = os.path.join(args.state_dir, "qmp.sock")
    lock_path = os.path.join(args.state_dir, "headless-vm.lock")
    pid_path = os.path.join(args.state_dir, "headless-vm.pid")

    disk = args.disk or os.path.join(args.bundle, "Data", DEFAULT_DISK_NAME)
    efi_vars = args.efi_vars or os.path.join(args.bundle, "Data", "efi_vars.fd")
    for path in (disk, efi_vars, EFI_CODE, QEMU_DYLIB, LAUNCHER):
        if not os.path.exists(path):
            log("ERROR required path missing: %s" % path)
            return 1

    lock = open(lock_path, "w")
    try:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError as err:
        if err.errno in (errno.EACCES, errno.EAGAIN):
            log("another headless VM wrapper already holds %s; no start requested" % lock_path)
            return 1
        raise
    lock.write(str(os.getpid()))
    lock.flush()

    canonical_run = os.path.realpath(disk).startswith(os.path.realpath(DEFAULT_BUNDLE) + os.sep)
    if canonical_run and not args.allow_utm:
        utm = pgrep_utm()
        if utm:
            log("ERROR UTM is running (pids=%s); refusing to open canonical disk in headless mode" % utm)
            return 1
    if not args.allow_existing_disk_user:
        users = [pid for pid in disk_user_pids(disk) if pid != os.getpid()]
        if users:
            log("ERROR disk appears in use by QEMU/UTM pids=%s; refusing duplicate start" % users)
            return 1

    for old in (qmp_sock, pid_path):
        try:
            os.unlink(old)
        except FileNotFoundError:
            pass

    cores = args.cpus // 2
    qemu_args = [
        "-L", QEMU_LIB,
        "-name", args.name,
        "-uuid", args.uuid,
        "-display", "none",
        "-serial", "file:" + SERIAL_LOG,
        "-nodefaults", "-vga", "none",
        "-device", "e1000,mac=%s,netdev=net0" % args.mac,
        "-netdev", "user,id=net0,hostfwd=%s" % args.hostfwd,
        "-device", "virtio-gpu-pci",
        "-cpu", "Haswell",
        "-smp", "cpus=%d,sockets=1,cores=%d,threads=2" % (args.cpus, cores),
        "-machine", "q35,hpet=on,vmport=off,i8042=off",
        "-accel", "hvf",
        "-global", "PIIX4_PM.disable_s3=1",
        "-global", "ICH9-LPC.disable_s3=1",
        "-drive", "if=pflash,format=raw,unit=0,file.filename=%s,file.locking=off,readonly=on" % EFI_CODE,
        "-drive", "if=pflash,unit=1,file.filename=%s" % efi_vars,
        "-m", str(args.memory_mb),
        "-device", "ide-hd,bus=ide.1,drive=drive910302A1,bootindex=1",
        "-drive", "if=none,media=disk,id=drive910302A1,file.filename=%s,discard=unmap,detect-zeroes=unmap" % disk,
        "-device", "virtio-rng-pci",
        "-qmp", "unix:%s,server=on,wait=off" % qmp_sock,
        "-D", QEMU_DEBUG,
    ]
    qlog = open(QEMU_LOG, "ab", buffering=0)
    log("starting headless QEMU name=%s disk=%s hostfwd=%s cpus=%d memory_mb=%d" % (args.name, disk, args.hostfwd, args.cpus, args.memory_mb))
    proc = subprocess.Popen(
        [LAUNCHER, QEMU_DYLIB] + qemu_args,
        stdin=subprocess.DEVNULL,
        stdout=qlog,
        stderr=subprocess.STDOUT,
        close_fds=True,
    )
    with open(pid_path, "w") as f:
        f.write(str(os.getpid()))
    log("headless QEMU wrapper pid=%d qemu_pid=%d" % (os.getpid(), proc.pid))

    stop_requested = {"value": False}

    def handle_signal(signum, _frame):
        stop_requested["value"] = True
        log("received signal %d; requesting graceful stop" % signum)

    signal.signal(signal.SIGTERM, handle_signal)
    signal.signal(signal.SIGINT, handle_signal)

    rc = 0
    while True:
        if stop_requested["value"]:
            rc = graceful_stop(proc, qmp_sock)
            log("headless QEMU stopped after signal rc=%s" % rc)
            rc = 0
            break
        code = proc.poll()
        if code is not None:
            log("headless QEMU exited unexpectedly rc=%s" % code)
            rc = 1 if code == 0 else code if code > 0 else 1
            break
        time.sleep(1)

    for path in (pid_path, qmp_sock):
        try:
            os.unlink(path)
        except FileNotFoundError:
            pass
    qlog.close()
    return rc


if __name__ == "__main__":
    sys.exit(main())
