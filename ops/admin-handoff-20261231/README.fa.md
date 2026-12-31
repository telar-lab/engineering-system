# بستهٔ اجرای Administrator — زیرساخت Headless تلار (Mac + Ubuntu)

**وضعیت: آماده برای اجرای Administrator؛ هنوز هیچ مرحلهٔ privileged روی Mac یا Ubuntu اجرا نشده است.**
این بسته مکمل شواهد ممیزی `2026-12-31` است و هیچ تغییر Production/PR/Workflow/Secret ایجاد نمی‌کند.

> ⚠️ **هشدار مهم:** نشست OpenCode فعلی روی همان VM کانونیکال (`telar-private-ci`) در حال اجراست. اگر VM کانونیکال را متوقف کنید، این نشست قطع می‌شود. مراحل توقف/بکاپ/کات‌اور را فقط از **Terminal محلی Mac یا کنسول فیزیکی** و در پنجرهٔ Maintenance اجرا کنید. تا زمانی که مسیر مستقل Backup/Restore با موفقیت تست نشده، VM کانونیکال را متوقف نکنید.

---

## ۱. محتویات بسته

```
admin-handoff-20261231/
├── README.fa.md                 این راهنما
├── RISKS.fa.md                  ریسک‌ها، محدودیت‌ها و چیزهایی که هنوز اثبات نشده
├── MANIFEST.sha256              SHA-256 همهٔ فایل‌های بسته (به‌جز خود manifest)
├── mac/
│   ├── common.sh                توابع مشترک و محافظ‌ها
│   ├── 00-preflight.sh          preflight فقط‌خواندنی (بدون sudo)
│   ├── 10-create-tunnel-key.sh  ساخت کلید ed25519 با passphrase + آیتم System Keychain
│   ├── 20-stop-canonical-vm.sh  توقف امن VM کانونیکال (نیازمند drill marker)
│   ├── 30-backup-vm.sh          بکاپ کامل از bundle متوقف‌شده + manifest
│   ├── 40-verify-backup.sh      بررسی مستقل manifest و SHA-256 دیسک
│   ├── 50-restore-test.sh       بوت bundle بازیابی‌شده روی پورت 2223 و بررسی host key
│   ├── 60-clear-loginwindow.sh  پاک‌کردن لیست بازیابی اپ‌های loginwindow
│   ├── 70-install-launchdaemons.sh  نصب ۴ LaunchDaemon سیستمی (با rollback خودکار)
│   ├── 80-postinstall-verify.sh بررسی سرویس‌ها/listenerها/فرآیندها
│   ├── 90-rollback-launchdaemons.sh بازگشت به بکاپ pre-install
│   ├── 91-restore-canonical-vm.sh  بازگردانی VM کانونیکال از بکاپ تأییدشده
│   └── assets/                  اسکریپت‌ها و plistهای نسخهٔ اصلاح‌شده
└── ubuntu/
    ├── 00-preflight.sh                        preflight فقط‌خواندنی (بدون sudo)
    ├── 10-stop-disable-mask-legacy-runners.sh توقف/disable/mask با preflight سخت‌گیرانهٔ GitHub
    ├── 11-archive-legacy-runner-state.sh      آرشیو root-only از state قدیمی
    ├── 20-install-logrotate.sh                نصب/پیکربندی logrotate سیستمی
    ├── 30-install-restricted-tunnel-key.sh    افزودن خط محدود authorized_keys
    ├── 80-rollback-legacy-runners.sh          برگشت unitهای legacy (بدون start)
    ├── 81-rollback-logrotate.sh               برگشت کانفیگ logrotate
    ├── 90-postcheck.sh                        بررسی نتیجه
    ├── run-all-ubuntu.sh                      اجراکنندهٔ مستقل و interactive همهٔ مراحل
    └── telar-infra.logrotate                  کانفیگ logrotate
```

---

## ۲. مجوزها و الزامات امنیتی

### Mac (`quy` با دسترسی Administrator)
- همهٔ اسکریپت‌های `10` تا `91` باید در **Terminal واقعی** و با `sudo` اجرا شوند: `sudo /path/.../script.sh`.
- اسکریپت‌ها در صورت نبودن TTY یا نبودن `EUID=0` بلافاصله خارج می‌شوند؛ همچنین از اجرای داخل MCP/pipe/پس‌زمینه با پیام خطا رد می‌شوند.
- رمز Administrator فقط در prompt خود `sudo` وارد می‌شود. اسکریپت‌ها رمز را نمی‌خوانند، ذخیره نمی‌کنند و در argv/env/log چاپ نمی‌کنند.
- `10-create-tunnel-key.sh` از `ssh-keygen` برای passphrase و از prompt تعاملی `security add-generic-password -w` استفاده می‌کند؛ passphrase هرگز در آرگومان خط فرمان یا فایل نوشته نمی‌شود.
- دسترسی‌های لازم: `sudo`، نوشتن در `/Library/LaunchDaemons` و `/Library/Keychains/System.keychain`، اجرای `ssh-keygen -w`/`security`، `utmctl`، `launchctl`.
- فقط فایل **`.pub`** کلید به Ubuntu منتقل می‌شود؛ کلید خصوصی هرگز از Mac خارج نمی‌شود.

### Ubuntu (`ciadmin` عضو sudo)
- اسکریپت‌های privileged با `sudo` در Terminal واقعی اجرا شوند؛ `run-all-ubuntu.sh` خودش standalone است و ترتیب مراحل را اجرا می‌کند و در اولین خطا متوقف می‌شود.
- `gh` باید قبلاً به‌عنوان کاربر `ciadmin` و با scope مناسب (`repo`/`workflow`) لاگین باشد، چون مرحلهٔ `10` قبل از توقف هر سرویس، نبود job فعال وابسته به runnerهای legacy را از GitHub API بررسی می‌کند و در صورت خطا **fail-closed** می‌شود.
- نصب `logrotate` از apt در صورت نبودن package انجام می‌شود؛ پس نیاز به دسترسی `apt` و اتصال شبکه/مخزن apt دارید.
- تغییر `authorized_keys` فقط یک خط با گزینه‌های محدودکننده اضافه می‌کند:
  `restrict,port-forwarding,permitlisten="127.0.0.1:18766"`.
- پیش از اجرا، `sshd -t` و `AllowTcpForwarding` بررسی می‌شود.

---

## ۳. ترتیب اجرای Mac

### مرحلهٔ ۰ — Preflight (بدون sudo)
```bash
cd /path/to/admin-handoff-20261231/mac
./00-preflight.sh
```
انتظار: `Mac preflight PASSED`. هشدارها (مثل نبودن کلید/Keychain یا marker) باید قبل از مرحلهٔ مربوطه برطرف شوند.

### مرحلهٔ ۱ — Drill کردن مسیر Backup/Restore (VM کانونیکال هنوز روشن است)
هدف: اثبات مستقل اینکه بکاپ و بازیابی کار می‌کنند، بدون دست‌زدن به VM کانونیکال. از یکی از bundleهای متوقف‌شدهٔ موجود استفاده کنید (مثلاً `telar-private-ci-backup-2026-12-17.utm`).

```bash
# 1) بکاپ از bundle متوقف‌شدهٔ قدیمی (برچسب drill)
sudo ./30-backup-vm.sh \
  --source-bundle "/Users/quy/Library/Containers/com.utmapp.UTM/Data/Documents/telar-private-ci-backup-2026-12-17.utm" \
  --label drill
# خروجی مسیر DEST را نشان می‌دهد؛ آن را در متغیر BDR قرار دهید.

# 2) تأیید مستقل manifest
sudo ./40-verify-backup.sh --backup "$BDR"

# 3) بازیابی و بوت آزمایشی روی 127.0.0.1:2223 (بدون دست‌زدن به canonical)
sudo ./50-restore-test.sh --backup "$BDR" --mode drill --port 2223
```
انتظار: `Method drill restore test PASSED` و ساخت فایل `/Users/quy/opencode-backups/mac-2026-12-26/METHOD_DRILL_PASSED`.
اسکریپت `50` تست را خودش به‌صورت graceful متوقف می‌کند و bundle آزمایشی را برای شواهد نگه می‌دارد (پاک نمی‌کند).

### مرحلهٔ ۲ — ساخت کلید تونل و آیتم System Keychain (بدون نیاز به توقف VM)
در **Terminal محلی Mac**:
```bash
sudo ./10-create-tunnel-key.sh
```
- یک passphrase قوی برای کلید وارد کنید (در prompt `ssh-keygen`).
- در prompt `security` **همان** passphrase را وارد کنید.
- خروجی fingerprint و مسیر `keys/tunnel_ed25519.pub` را ثبت کنید.
- اسکریپت بررسی می‌کند کلید passphrase داشته باشد و آیتم Keychain در `System.keychain` ساخته شده باشد. رمز چاپ نمی‌شود.
- **مهم:** `security` فقط وقتی می‌تواند passphrase را بدون قرارگرفتن در argv بپرسد که keychain پیش‌فرض root موقتاً روی System.keychain تنظیم شود؛ اسکریپت این کار را انجام و سپس مقدار قبلی را بازمی‌گرداند.

### مرحلهٔ ۳ — نصب کلید عمومی روی Ubuntu
فایل `/Users/quy/telar-mac-agent/keys/tunnel_ed25519.pub` را به Ubuntu منتقل کنید و در Ubuntu اجرا کنید:
```bash
sudo ./30-install-restricted-tunnel-key.sh /path/to/tunnel_ed25519.pub
```
انتظار: `OK installed restricted tunnel key (fingerprint ...)`.

### مرحلهٔ ۴ — توقف امن VM کانونیکال (فقط با تأیید پنجرهٔ Maintenance)
**پیش‌تر مطمئن شوید هیچ کار Production یا Session مهمی روی VM نیست و می‌دانید نشست OpenCode قطع می‌شود.**
```bash
sudo ./20-stop-canonical-vm.sh
```
اسکریپت:
- فقط با وجود drill marker اجرا می‌شود؛
- با `utmctl stop --request <uuid>` توقف graceful را درخواست می‌کند؛
- تا ۱۸۰ ثانیه منتظر آزادشدن دیسک می‌ماند؛
- `UTM.app` را می‌بندد و در پایان تأیید می‌کند هیچ process/QEMU/UTM و هیچ handle بازی روی فایل qcow2 وجود ندارد؛
- در صورت شکست، هیچ کپی از دیسک نمی‌گیرد و متوقف می‌شود.

### مرحلهٔ ۵ — بکاپ و تأیید و تست بازیابی از VM کانونیکال
VM کانونیکال باید متوقف بماند (اسکریپت‌های 30/50/70 دوباره بررسی می‌کنند).
```bash
sudo ./30-backup-vm.sh --label canonical
# مسیر DEST را در متغیر BDR_CANON قرار دهید
sudo ./40-verify-backup.sh --backup "$BDR_CANON"
sudo ./50-restore-test.sh --backup "$BDR_CANON" --mode canonical --port 2223
```
انتظار:
- `Backup verified: ...`
- `Backup verification PASS`
- `Canonical restore test PASSED` (fingerprint میزبان بازیابی‌شده با `headless-known_hosts` پین‌شده مطابقت دارد).
- فایل‌های نشانگر: `$BDR_CANON/BACKUP_VERIFIED`, `VERIFY_PASSED`, `RESTORE_TEST_PASSED`.

> نکته: بکاپ روی همان Data volume ذخیره می‌شود و APFS/کپی مستقل است؛ برای Disaster Recovery آفلاین/خارج از سیستم، نسخهٔ خارجی جداگانه لازم است.

### مرحلهٔ ۶ — نصب LaunchDaemonهای سیستمی (Cutover)
پیش‌شرط: `$BDR_CANON` سه نشانگر بالا را داشته باشد، VM کانونیکال هنوز متوقف باشد و مرحلهٔ Ubuntu `30` (نصب کلید عمومی محدود) قبلاً انجام شده باشد؛ در غیر این صورت `70` پس از نصب، verify را ناموفق می‌بیند و به‌صورت خودکار rollback می‌کند. اسکریپت `70` در preflight هش دیسک کانونیکال و fingerprint پین‌شدهٔ `known_hosts` را بررسی می‌کند و اگر VM تغییر کرده باشد متوقف می‌شود.
```bash
sudo ./70-install-launchdaemons.sh
```
- ابتدا از پیکربندی فعلی بکاپ root-only در `/Users/quy/opencode-backups/mac-2026-12-26/headless-install-<UTC>` می‌گیرد.
- فایل‌های اصلاح‌شدهٔ `run-headless-vm.py`، `rotate-logs.sh`، اسکریپت تونل/askpass و plistها را در مسیرهای agent نصب می‌کند.
- LaunchAgentهای کاربری متضاد را bootout و به `~/Library/LaunchAgents-disabled/` منتقل می‌کند.
- ۴ LaunchDaemon سیستمی `root:wheel 644` در `/Library/LaunchDaemons` نصب و bootstrap می‌شود:
  `com.telar.headless-vm`, `com.telar.mac-agent-mcp`, `com.telar.mac-agent-tunnel`, `com.telar.log-maintenance`.
- در صورت خطا در هر مرحله بعد از بکاپ، rollback خودکار با `90-rollback-launchdaemons.sh` تلاش می‌شود.
- بعد از نصب، `RunAtLoad` باعث بالا آمدن VM به‌صورت headless می‌شود؛ `70` به‌صورت خودکار `80-postinstall-verify.sh` را اجرا می‌کند و فقط در صورت PASS، نصب را کامل اعلام می‌کند؛ هر شکست verify باعث rollback خودکار می‌شود.
- wrapper به‌صورت پیش‌فرض `4 vCPU` (متناسب با ۴ هستهٔ فیزیکی Mac) و `4096 MiB` RAM اجرا می‌کند؛ برای تغییر بعدی می‌توان در plist آرگومان `--cpus`/`--memory-mb` افزود.

### مرحلهٔ ۷ — بررسی مستقل پس از نصب (اختیاری/تکرارپذیر)
`70` این بررسی را خودکار انجام می‌دهد؛ برای مشاهدهٔ مستقل یا پس از هر تغییر:
```bash
sudo ./80-postinstall-verify.sh
```
انتظار `POSTINSTALL VERIFY PASSED` برای:
- load بودن هر ۴ system label؛
- نبودن LaunchAgentهای کاربری و نبودن UTM/QEMULauncher گرافیکی؛
- وجود processهای wrapper/QEMU headless، node MCP و ssh تونل؛
- listenerهای `127.0.0.1:2222` و `127.0.0.1:18765`؛
- تطابق fingerprint میزبان با known_hosts پین‌شده.

### مرحلهٔ ۸ — پاک‌سازی loginwindow و تست Cold Boot فیزیکی
قبل از خاموش‌کردن فیزیکی Mac:
```bash
./60-clear-loginwindow.sh
```
سپس **هیچ اپ GUI اجرا نکنید** و Mac را خاموش و دوباره روشن کنید؛ در صفحهٔ Login مکث کنید و لاگین نکنید. سپس از Ubuntu یا مسیر مستقل (مثلاً iPhone/OpenTunnel یا پس از ورود برای جمع‌آوری لاگ‌ها) بررسی کنید:
- listenerهای 2222/18765 روی Mac و 18766 روی Ubuntu؛
- پاسخ MCP/OpenCode؛
- نبودن پنجره/آیکون Dock/UTM GUI/Terminal/Node/QEMU window؛
- نبودن restart loop در `launchctl print system/com.telar.*` و لاگ‌ها.
این تست باید **دو بار** تکرار شود و شواهد UTC ثبت شود. این بسته فقط ابزار و دستورها را آماده می‌کند؛ نتیجهٔ Cold Boot و iPhone باید در گزارش نهایی با شواهد واقعی ثبت شود.

---

## ۴. ترتیب اجرای Ubuntu

### Preflight (بدون sudo)
```bash
cd /path/to/admin-handoff-20261231/ubuntu
./00-preflight.sh
```
انتظار `UBUNTU PREFLIGHT PASSED`. اگر `gh auth status` خطا داد، ابتدا با کاربر `ciadmin` لاگین/توکن را درست کنید (توکن فعلی حدود `2026-12-31T19:36Z` منقضی می‌شود).

### اجرای کامل با اسکریپت standalone
در Terminal واقعی Ubuntu:
```bash
sudo ./run-all-ubuntu.sh --pubkey /path/to/tunnel_ed25519.pub
# یا اگر کلید را جداگانه نصب می‌کنید:
sudo ./run-all-ubuntu.sh --skip-key
```
این اسکریپت به‌ترتیب اجرا می‌کند:
1. `00-preflight.sh` با کاربر `ciadmin`؛
2. `10-stop-disable-mask-legacy-runners.sh` — قبل از هر توقف، از GitHub بررسی می‌کند هیچ runner registration یا job فعال/صف‌شدهٔ وابسته به runnerهای legacy وجود نداشته باشد؛ در غیر این صورت fail-closed و بدون تغییر سرویس خارج می‌شود؛
3. `11-archive-legacy-runner-state.sh` — آرشیو root-only؛
4. `20-install-logrotate.sh` — نصب logrotate (در صورت نیاز) و نصب `/etc/logrotate.d/telar-infra`؛
5. `30-install-restricted-tunnel-key.sh` — در صورت ارائهٔ `--pubkey`؛
6. `90-postcheck.sh` — بررسی نهایی.

### اجرای مرحله‌به‌مرحله (اختیاری)
```bash
sudo ./10-stop-disable-mask-legacy-runners.sh
sudo ./11-archive-legacy-runner-state.sh
sudo ./20-install-logrotate.sh
sudo ./30-install-restricted-tunnel-key.sh /path/to/tunnel_ed25519.pub
sudo ./90-postcheck.sh
```

### بررسی نتیجه
- `systemctl is-active <unit>` و `systemctl is-enabled <unit>` برای دو unit باید `inactive`/`masked` باشند.
- `ps -eo pid,user,args | grep -E '/opt/actions-runner/(otragh|dama)/(bin/Runner\.Listener|runsvc\.sh)'` نباید خروجی داشته باشد.
- `logrotate -d /etc/logrotate.d/telar-infra` بدون خطا.
- `systemctl is-active logrotate.timer` (یا وجود `/etc/cron.daily/logrotate`).
- `grep -c 'restrict,port-forwarding,permitlisten="127.0.0.1:18766"' /home/ciadmin/.ssh/authorized_keys` باید `1` باشد.
- `sshd -t` موفق و `AllowTcpForwarding` برابر `no` نباشد.

---

## ۵. Rollback

### Mac
- بازگشت کامل نصب LaunchDaemon و LaunchAgentها و فایل‌های agent به وضعیت قبل:
```bash
sudo ./90-rollback-launchdaemons.sh --backup /Users/quy/opencode-backups/mac-2026-12-26/headless-install-<UTC>
```
- بازگردانی VM کانونیکال از بکاپ تأییدشده (بکاپ فعلی به‌صورت rename حفظ می‌شود):
```bash
sudo ./91-restore-canonical-vm.sh --backup "$BDR_CANON"
```
- کلید ساخته‌شده و آیتم Keychain فقط additive هستند؛ حذف آن‌ها در این بسته خودکار نیست و در صورت نیاز باید دستی و با تأیید Administrator انجام شود.

### Ubuntu
```bash
sudo ./80-rollback-legacy-runners.sh --unit-backup /var/backups/telar/legacy-units-<UTC>
sudo ./81-rollback-logrotate.sh --backup /var/backups/telar/logrotate-<UTC>
```
`80` واحدها را از بکاپ برمی‌گرداند، unmask و دوباره enable می‌کند ولی **آن‌ها را start نمی‌کند**.

---

## ۶. دستورهای بررسی سریع (Result-check)

### Mac
```bash
# وضعیت LaunchDaemonها
for l in com.telar.headless-vm com.telar.mac-agent-mcp com.telar.mac-agent-tunnel com.telar.log-maintenance; do
  sudo launchctl print system/$l >/dev/null && echo "loaded=$l" || echo "MISSING=$l"
done
# listenerها
nc -z -w 2 127.0.0.1 2222 && echo ssh_2222_ok
nc -z -w 2 127.0.0.1 18765 && echo mcp_18765_ok
# no GUI UTM / QEMULauncher
pgrep -fl '/Applications/UTM.app/Contents/MacOS/UTM|QEMULauncher' || echo no_utm_gui
# headless processes
ps -axo pid,user,args | grep -E 'run-headless-vm.py|node server.js|start-reverse-tunnel-headless.sh|rotate-logs.sh' | grep -v grep
# host key
ssh-keyscan -p 2222 127.0.0.1 2>/dev/null | ssh-keygen -lf -
```

### Ubuntu
```bash
systemctl status actions.runner.telar-lab-otragh.telar-private-ci-otragh.service \
                actions.runner.telar-lab-hossein-mahdavi-services.telar-private-ci-dama.service || true
sshd -T | grep -i allowtcpforwarding
ss -ltnp | grep -E '18766|49374' || true
curl -sS -o /dev/null -w 'mcp=%{http_code}\n' --max-time 5 http://127.0.0.1:18766/
curl -sS -o /dev/null -w 'opencode=%{http_code}\n' --max-time 5 http://127.0.0.1:49374/api/info
```
`opencode` معمولاً `401` برمی‌گرداند که نشانهٔ سلامت سرویس است؛ MCP باید پاسخ HTTP معتبر/initialize بدهد.

### GitHub
```bash
gh api repos/telar-lab/otragh/actions/runners --jq '.runners[] | [.name,.status,.busy] | @tsv'
gh api repos/telar-lab/hossein-mahdavi-services/actions/runners --jq '.runners[] | [.name,.status,.busy] | @tsv'
```
همهٔ runnerهای اختصاصی باید `offline`/`busy=false` باشند و job فعال وابسته به legacy وجود نداشته باشد.

---

## ۷. SHA-256

فایل `MANIFEST.sha256` شامل SHA-256 تمام فایل‌های این بسته است. بررسی یکپارچگی:
```bash
cd /path/to/admin-handoff-20261231
shasum -a 256 -c MANIFEST.sha256
```
(روی Ubuntu: `sha256sum -c MANIFEST.sha256`)

---

## ۷.۵. تصمیم معماری شبکه (User Networking در برابر vmnet-shared)

برای اجرای headless، **QEMU user networking با `-netdev user,id=net0,hostfwd=tcp:127.0.0.1:2222-:22` انتخاب شده است** (نه `vmnet-shared`):

- `vmnet-shared` به entitlement امنیتی `com.apple.vm.networking`/UTM QEMUHelper و bridge میزبان وابسته است؛ `qemu-headless-launcher` سفارشی فقط entitlementهای `hypervisor` و `allow-jit` را دارد و بدون تغییر signing/entitlement نمی‌تواند `vmnet-shared` را اجرا کند.
- user networking بدون root/daemon اضافی، فقط SSH مهمان را روی `127.0.0.1:2222` در دسترس می‌گذارد؛ تونل معکوس Mac→Ubuntu از همان مسیر استفاده می‌کند و مهمان با DHCP آدرس `10.0.2.15` می‌گیرد.
- دسترسی iPhone به OpenCode به IP مهمان وابسته نیست: OpenCode remote/OpenTunnel روی سرور Ubuntu فعال است (`remoteAccepted=true`، route ذخیره‌شده در `~/.config/opencode/service.json` و اتصال‌های خروجی فعال به Cloudflare)؛ خروجی NAT در user networking این مسیر را برای Wi-Fi و Cellular حفظ می‌کند. باید پس از cutover و Cold Boot با iPhone واقعی تأیید شود.
- در معماری فعلی `vmnet-shared` نیز مهمان فقط روی bridge داخلی Mac (`192.168.64.0/24`) بود و از LAN (`10.193.20.0/24`) مستقیماً در دسترس نبود؛ بنابراین LAN دستگاه‌های دیگر تغییری نمی‌کند. تنها آدرس SSH از Mac از `192.168.64.2` به `127.0.0.1:2222` منتقل می‌شود (با همان known_hosts پین‌شده).
- محدودیت آگاهانه: در user networking دسترسی مستقیم LAN به پورت‌های مهمان وجود ندارد؛ اگر روزی لازم شد، باید با entitlement/امضا یا port-forward کنترل‌شده روی Mac طراحی و تست شود.

## ۸. چیزهایی که این بسته اثبات نمی‌کند

- این بسته فقط scripts/plists/docs است؛ اجرای privileged انجام نشده و هیچ پذیرشی (PASS) بدون شواهد واقعی مجاز نیست.
- Cold Boot بدون Login، نبودن پنجره/Dock، دسترسی واقعی iPhone در Wi-Fi/Cellular، و بازیابی شبکه پس از قطع/وصل هنوز **NOT TESTED** هستند.
- Benchmark نهایی CPU/RAM بعد از توقف loop اتراغ و بکاپ/restore باید در پنجرهٔ Maintenance اندازه‌گیری شود.
- بکاپ روی همان دیسک Mac جایگزین بکاپ خارج از سیستم/آفلاین نیست.
- جزئیات کامل ریسک‌ها در `RISKS.fa.md`.

## ۹. ترتیب کمینه و پاسخ «یک نشست Mac + یک نشست Ubuntu»

ترتیب کمینه با کمترین جابه‌جایی Administrator (همه از یک حضور فیزیکی روی Mac، با یک Terminal ادمین Mac و یک نشست root در Ubuntu):

1. **Mac:** `00-preflight.sh` → `sudo ./10-create-tunnel-key.sh` (ساخت کلید و آیتم System Keychain؛ فایل `.pub` را به Ubuntu منتقل کنید).
2. **Ubuntu (یک نشست):** `sudo ./run-all-ubuntu.sh --pubkey /path/to/tunnel_ed25519.pub` (پیش‌نیاز: توکن `gh` معتبر؛ اکنون تا حدود `2026-12-31T19:36Z`). این کار loop واحد legacy را متوقف و state را آرشیو، `logrotate` را نصب و کلید تونل را نصب می‌کند. این تغییرات باید **قبل از توقف VM کانونیکال** انجام شوند تا در بکاپ کانونیکال ثبت شوند.
3. **Mac:** drill مسیر بکاپ/بازیابی روی bundle قدیمی (`30` → `40` → `50 --mode drill`) در حالی که VM کانونیکال هنوز روشن است؛ سپس `20-stop-canonical-vm.sh` (نیازمند drill marker؛ نشست داخل VM قطع می‌شود)، سپس `30` بکاپ کانونیکال → `40` → `50 --mode canonical` → `70` (که `80` را خودکار اجرا و در صورت شکست rollback می‌کند) → `60-clear-loginwindow.sh`.
4. **فیزیکی:** دو بار Restart/Cold Boot بدون Login و بررسی نبودن پنجره/Dock/UTM/Terminal/Node، سپس تست واقعی iPhone در Wi-Fi و Cellular و قطع/وصل شبکه. این موارد نیاز به تأیید فیزیکی دارند و صرفاً با اسکریپت اثبات نمی‌شوند.

- **آیا یک نشست کوتاه Mac کافی است؟** برای همهٔ کارهای privileged Mac (کلید/Keychain، drill، توقف VM، بکاپ/verify/restore، cutover و rollback احتمالی) یک نشست Terminal ادمین Mac کافی است؛ فقط ممکن است sudo در فاصلهٔ مراحل طولانی دوباره رمز بخواهد. تست‌های Cold Boot و iPhone نیازمند حضور فیزیکی جداگانه‌اند ولی مجوز ریشهٔ جدید نمی‌خواهند.
- **آیا یک نشست Ubuntu کافی است؟** بله، اگر `run-all-ubuntu.sh` یک‌بار با کلید عمومی آماده و توکن معتبر `gh` اجرا شود؛ در صورت شکست میانی، اسکریپت متوقف و rollbackها (`80`/`81`) جداگانه در همان نشست اجرا می‌شوند.
- اگر `70` به دلیل نبودن کلید Ubuntu یا خطای verify rollback کند، VM کانونیکال متوقف می‌ماند؛ علت را رفع و `70` را دوباره اجرا کنید (نشانگرهای بکاپ/verify/restore حفظ می‌شوند).
