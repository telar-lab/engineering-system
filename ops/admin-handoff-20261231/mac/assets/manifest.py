#!/usr/bin/env python3
"""Emit sorted SHA-256 manifest for every regular file in a VM bundle."""
import hashlib
import os
import sys


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(1024 * 1024)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def main():
    if len(sys.argv) != 2:
        sys.stderr.write("usage: manifest.py <bundle-dir>\n")
        return 2
    root = os.path.abspath(sys.argv[1])
    if not os.path.isdir(root):
        sys.stderr.write("not a directory: %s\n" % root)
        return 2
    entries = []
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames.sort()
        for name in sorted(filenames):
            full = os.path.join(dirpath, name)
            if os.path.islink(full) or not os.path.isfile(full):
                continue
            rel = os.path.relpath(full, root)
            entries.append((rel, full))
    for rel, full in sorted(entries):
        print("%s  %s" % (sha256(full), rel))
    return 0


if __name__ == "__main__":
    sys.exit(main())
