# ریسک‌ها، محدودیت‌ها و وضعیت اثبات‌نشده — بستهٔ Administrator (2026-12-31)

## ۱. محدودیت‌های اجرایی فعلی
- **هیچ اسکریپت privileged در این بسته اجرا نشده است.** نه کلید Production ساخته شده، نه آیتم System Keychain، نه LaunchDaemon سیستمی نصب شده، نه VM کانونیکال متوقف/بکاپ/بازیابی شده و نه سرویس Ubuntu تغییر کرده است.
- `sudo` روی Mac فقط با TTY تعاملی کار می‌کند؛ MCP (`run_sensitive_command`) TTY و prompt امن رمز ندارد. اجرای این بسته باید از Terminal محلی Mac یا کنسول فیزیکی انجام شود.
- `sudo` روی Ubuntu نیز interactive authentication می‌خواهد؛ اسکریپت‌ها باید در Terminal واقعی Ubuntu اجرا شوند.
- **نشست OpenCode فعلی روی VM کانونیکال است.** اجرای `20-stop-canonical-vm.sh` نشست را قطع می‌کند؛ باید از بیرون VM (Mac/کنسول) اجرا شود.

## ۲. ریسک‌های Backup / Restore
- بکاپ در `30-backup-vm.sh` فقط وقتی اجرا می‌شود که process/QEMU/UTM و `lsof` هیچ دسترسی بازی به qcow2 نداشته باشند؛ در غیر این صورت متوقف می‌شود. کپی از qcow2 در حال اجرا انجام نمی‌شود.
- بکاپ روی همان Data volume (مسیر `/Users/quy/opencode-backups/mac-2026-12-26`) ساخته می‌شود. این یک بکاپ مستقل از نظر process/زمان است اما **Disaster Recovery خارج از سیستم/آفلاین** محسوب نمی‌شود. کپی خارجی جداگانه باید توسط Administrator و با تأیید انجام شود.
- `ditto` فضای کامل bundle را مصرف می‌کند (حدود ۱۵ GiB برای canonical)؛ preflight فضای آزاد را بررسی می‌کند. اگر فضا کم باشد، عملیات بدون تغییر متوقف می‌شود.
- `50-restore-test.sh` روی پورت `2223` بوت می‌کند و VM کانونیکال را تغییر نمی‌دهد؛ اما اگر پورت اشغال باشد یا host key مطابقت نکند، fail می‌شود. تست drill روی bundle قدیمی (۱۲-۱۷) ممکن است host key متفاوت داشته باشد و در حالت drill بررسی fingerprint غیرفعال است.
- بازبودن پورت `2223` توسط QEMU user-net به‌تنهایی به معنی آماده‌شدن sshd داخل VM نیست؛ `50` و `80` اکنون تا دریافت واقعی host key نوع `ssh-ed25519` از طریق `ssh-keyscan` تلاش می‌کنند و سپس fingerprint را بررسی می‌کنند. `50` توقف graceful را به PID واقعی wrapper پایتون (از فایل pid در state dir) می‌فرستد، نه صرفاً به پروسهٔ والد `sudo`؛ اگر فایل PID هنوز در مسیر خطای زودهنگام نوشته نشده باشد، فقط پردازه‌های دارای `--state-dir` یکتای همان اجرا را پیدا و متوقف می‌کند تا VM تست یتیم نماند. `80` نیز برای ظاهر شدن process تونل SSH تا ۹۰ ثانیه صبر می‌کند (پس از آماده‌شدن 2222) تا race زمان‌بندی باعث rollback نادرست نشود.
- `40-verify-backup.sh` قبل از هر بررسی، نشانگر قدیمی `VERIFY_PASSED` را حذف می‌کند و در صورت شکست محاسبه/تطابق manifest، نشانگر تأیید نمی‌سازد؛ بنابراین نتیجهٔ تأیید قبلی پس از تغییر یا خرابی بکاپ قابل اتکا نیست.
- `91-restore-canonical-vm.sh` قبل از جایگزینی، bundle فعلی را با rename حفظ می‌کند و manifest را دوباره بررسی می‌کند؛ در صورت شکست manifest، restore قبلی برمی‌گردد. با این حال پیش از اجرا باید تأیید شود VM/UTM متوقف است و فضای کافی وجود دارد.

## ۳. ریسک‌های Key / Keychain
- کلید `tunnel_ed25519` با passphrase ساخته می‌شود و در `600` با مالک `quy` نگهداری می‌شود. فقط فایل `.pub` باید به Ubuntu منتقل شود.
- `security add-generic-password` در macOS فقط وقتی `-w` را بدون آرگومان و به‌صورت آخرین گزینه بدهید prompt امن دارد و این حالت فقط روی keychain پیش‌فرض کار می‌کند. اسکریپت `10` موقتاً keychain پیش‌فرض root را به `System.keychain` تغییر می‌دهد، prompt می‌کند و سپس مقدار قبلی را برمی‌گرداند. اگر این عملیات ناموفق باشد، آیتم ساخته نمی‌شود و اسکریپت خطا می‌دهد.
- ACL آیتم System Keychain با `-T /usr/bin/security` تنظیم می‌شود. باید در Cutover بررسی شود که `headless-ssh-askpass.sh` بدون هیچ prompt گرافیکی/Keychain unlock کار می‌کند؛ در غیر این صورت `com.telar.mac-agent-tunnel` loop می‌زند و باید rollback شود.
- اگر Keychain هنگام بوت بدون Login قفل باشد، تونل ممکن است بالا نیاید؛ این دقیقاً یکی از مواردی است که فقط با Cold Boot فیزیکی واقعی قابل اثبات است (فعلاً NOT TESTED).
- حذف/چرخش کلید و آیتم Keychain در این بسته خودکار نیست و نیاز به تأیید جداگانهٔ Administrator دارد.

## ۴. ریسک‌های LaunchDaemon / Cutover
- اسکریپت `70` قبل از هر تغییر، هش دیسک کانونیکال را با بکاپ تأییدشده مقایسه می‌کند و فقط با وجود نشانگرهای `BACKUP_VERIFIED`، `VERIFY_PASSED` و `RESTORE_TEST_PASSED` اجرا می‌شود.
- تصمیم معماری شبکه: **QEMU user networking** (`-netdev user,id=net0,hostfwd=tcp:127.0.0.1:2222-:22`) انتخاب شد. دلیل: `vmnet-shared` به entitlement `com.apple.vm.networking`/UTM QEMUHelper وابسته است، در حالی که `qemu-headless-launcher` فقط entitlementهای `hypervisor`/`allow-jit` دارد؛ user networking بدون root/daemon اضافی کار می‌کند و فقط `127.0.0.1:2222` را باز می‌کند. مسیر iPhone به IP مهمان وابسته نیست: OpenCode remote/OpenTunnel فعال است (`remoteAccepted=true`، route در `~/.config/opencode/service.json` و اتصال‌های خروجی Cloudflare از سرور Ubuntu) و NAT خروجی user networking آن را حفظ می‌کند. در معماری قبلی `vmnet-shared` هم مهمان فقط روی bridge داخلی Mac (`192.168.64.0/24`) بود و از LAN (`10.193.20.0/24`) مستقیم در دسترس نبود؛ بنابراین LAN دستگاه‌های دیگر تغییر نمی‌کند. تنها آدرس SSH از Mac به `127.0.0.1:2222` (با همان known_hosts پین‌شده) منتقل می‌شود. محدودیت آگاهانه: user networking دسترسی مستقیم LAN به پورت‌های مهمان ندارد. پذیرش واقعی iPhone (Wi-Fi/Cellular) و Cold Boot همچنان **NOT TESTED** است و باید با دستگاه فیزیکی ثبت شود.
- در صورت خطا بعد از ساخت بکاپ، rollback خودکار از طریق `90-rollback-launchdaemons.sh` تلاش می‌شود؛ `70` پس از نصب، `80-postinstall-verify.sh` را خودکار اجرا می‌کند و هر شکست verify نیز rollback خودکار را فعال می‌کند. rollback ابتدا همهٔ jobهای جدید را bootout می‌کند، فایل‌های agent را برمی‌گرداند و سپس plistهای قبلی را bootstrap می‌کند تا سرویس قدیمی با فایل جدید شروع نشود. با این حال rollback خودکار در محیط واقعی هنوز آزموده نشده و باید در پنجرهٔ Maintenance پایش شود.
- `70` فایل‌های agent از جمله `run-headless-vm.py` جدید را نصب می‌کند. نسخهٔ جدید پارامترهای `--cpus` و `--memory-mb` را اعتبارسنجی می‌کند، پیش‌فرض `4 vCPU`/`4096 MiB` دارد (قابل تغییر در plist) و از دسترسی هم‌زمان به دیسک canonical جلوگیری می‌کند؛ اما تغییر رفتار wrapper باید پس از نصب با `80-postinstall-verify.sh` و تست Cold Boot تأیید شود. `70` همچنین fingerprint پین‌شدهٔ `known_hosts` را قبل از cutover بررسی می‌کند.
- پاک‌کردن `TALAppsToRelaunchAtLogin` در حالی که GUI فعال است پایدار نیست و loginwindow ممکن است دوباره آن را پر کند. باید بلافاصله قبل از خاموش‌کردن فیزیکی (بدون اجرای اپ GUI) دوباره اجرا و پس از Cold Boot بررسی شود.
- UTM GUI باید کامل بسته باشد؛ در غیر این صورت `run-headless-vm.py` و اسکریپت‌های 30/50/70 refuse می‌کنند.
- `RunAtLoad` بلافاصله پس از نصب، VM را headless بالا می‌آورد. این مورد در تست Cold Boot باید با «دو بوت فیزیکی مستقل» اثبات شود، نه فقط با `launchctl kickstart`.
- LaunchDaemonهای فعلی از قبل نصب نشده‌اند؛ اما اگر نسخهٔ قدیمی روی سیستم باشد، `70` ابتدا آن را backup و bootout می‌کند.

## ۵. ریسک‌های Ubuntu
- `10-stop-disable-mask-legacy-runners.sh` قبل از توقف هر unit، از GitHub API بررسی می‌کند که runner registration قدیمی باقی نمانده و هیچ run/job فعال یا queued وابسته به runnerهای legacy (`telar-private-ci-otragh`, `telar-private-ci-dama`, labelهای `linux-ci`/`telar-private-ci` یا هر job با label `self-hosted`) وجود نداشته باشد. اگر `gh` احراز هویت نداشته باشد یا API خطا بدهد یا query ناموفق باشد، **هیچ سرویسی متوقف نمی‌شود** و اسکریپت با خطا خارج می‌شود. پارس خروجی job با جداکنندهٔ غیرفاصله انجام می‌شود تا `runner_name` خالی (jobهای queued) باعث جابه‌جایی ستون‌ها نشود.
- بررسی GitHub در لحظهٔ اجرا انجام می‌شود و پنجرهٔ زمانی کوچکی بین بررسی و توقف وجود دارد؛ بهتر است در پنجرهٔ Maintenance و بدون job در حال اجرا انجام شود.
- `80-rollback-legacy-runners.sh` واحدها را از بکاپ برمی‌گرداند اما آن‌ها را start نمی‌کند؛ فعال‌سازی مجدد باید آگاهانه انجام شود.
- `20-install-logrotate.sh` در صورت نبودن `logrotate` از `apt-get install` استفاده می‌کند و به مخزن apt/شبکه نیاز دارد؛ اگر package در دسترس نباشد بدون تغییر کانفیگ متوقف می‌شود. کانفیگ ابتدا در فایل کاندید اعتبارسنجی (`logrotate -d`) می‌شود و فقط در صورت موفقیت به‌صورت اتمیک جای کانفیگ قبلی را می‌گیرد؛ در صورت شکست، کانفیگ قبلی دست‌نخورده می‌ماند.
- کانفیگ logrotate از `copytruncate` استفاده می‌کند؛ برای لاگ‌های فعال ممکن است چند خط از دست برود ولی سرویس restart نمی‌شود. مسیرها باید مطابق حالت واقعی Ubuntu باشند.
- `30-install-restricted-tunnel-key.sh` فقط یک خط با محدودیت `restrict,port-forwarding,permitlisten="127.0.0.1:18766"` اضافه می‌کند؛ اگر کلید تکراری با گزینهٔ متفاوت باشد، fail می‌کند. در صورت شکست `sshd -t`، `AllowTcpForwarding=no` یا verification، خط اضافه‌شده حذف و `authorized_keys` قبلی از بکاپ root-only بازگردانده می‌شود.
- توکن `gh` فعلی (`telar-lab`) حدود `2026-12-31T19:36Z` منقضی می‌شود؛ پیش از اجرا باید معتبر باشد.

## ۶. موارد اثبات‌نشده (NOT TESTED / BLOCKED)
- دو Cold Boot فیزیکی بدون Login macOS و تأیید نبودن پنجره/Dock/UTM/Terminal/Firefox.
- دسترسی واقعی iPhone (Wi-Fi و Cellular) به OpenCode و تست قطع/وصل شبکه و بازیابی تونل/MCP.
- Benchmark نهایی CPU/RAM بعد از حذف loop اتراغ و انتخاب vCPU/RAM؛ فعلاً فقط اندازه‌گیری قبل از تغییر داریم (QEMULauncher حدود ۲۰۰–۳۰۰٪ CPU روی 8 vCPU/4096 MB).
- تأیید زندهٔ MSI/WSL2 و به‌روزرسانی Notion (ابزار/دسترسی در محیط فعلی موجود نیست).
- Merge شدن PR #52 یا PRهای #101/#71 و تغییرات Vercel/Production؛ این‌ها تصمیم Owner هستند و در این بسته انجام نمی‌شوند.

## ۷. تصمیم‌های باز Owner
- PR #52 باز و unmerged است؛ PRهای #101 و #71 نیز باز/Draft/unmerged هستند و به Owner/Vercel isolation نیاز دارند.
- تغییر Workflowها یا runner governance بدون تأیید Owner انجام نمی‌شود.
- حذف بکاپ‌ها/بسته‌های تست یا تغییرات برگشت‌ناپذیر نیاز به تأیید جداگانه دارد.
