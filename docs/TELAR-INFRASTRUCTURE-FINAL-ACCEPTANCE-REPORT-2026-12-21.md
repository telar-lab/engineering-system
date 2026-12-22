# گزارش نهایی پذیرش زیرساخت Telar Otagh Lab — 2026-12-21

> به‌روزرسانی نهایی: 2026-12-22 (وقت محلی MSI، UTC+03:30). این گزارش برای ممیزی مستقل ChatGPT تهیه شده و جایگزین هیچ‌کدام از گزارش‌های تاریخی نمی‌شود؛ تاریخچه در `docs/workstation-readiness-and-private-ci-2026-12-19.md` حفظ شده است. هیچ توکن، رمز، لینک Pairing، QR، کلید SSH یا آدرس محرمانه‌ای در این سند وجود ندارد.

| مورد | مقدار |
| --- | --- |
| میزبان MSI | `DESKTOP-GNMT8VB` — Windows 10 Enterprise 22H2 build `19045.6456` — MSI CX61 2PC — Core i7-4710MQ — 7.92 GB RAM — HDD مکانیکی |
| شاخهٔ مستندات | `telar-lab/engineering-system` — PR #43 (Draft) — `docs/msi-workstation-readiness-2026-12-19` |
| سند عملیاتی | `docs/msi-wsl-ci-runner-operations-2026-12-21.md` |
| ران پذیرش MySQL | `telar-lab/otragh` — run `51021473944` — job `157522296083` — commit `cf9f575646c58e37804aef85919e2ff812e142cd` — **SUCCESS** |
| Notion | در این محیط ابزار/توکن Notion وجود ندارد؛ به‌روزرسانی انجام نشد؛ متن آمادهٔ ثبت در پیوست ارائه شده است |

---

## ۱. خلاصهٔ مدیریتی

زیرساخت CI خصوصی و بدون هزینهٔ MSI تکمیل و در وضعیت فعلی تأیید شد: چهار Runner repository-scoped روی یک میزبان WSL2، جداسازی WSL، Docker، محدودیت منابع، راه‌اندازی خودکار با Scheduled Taskهای S4U، و اجرای واقعی Job روی هر چهار مخزن. پذیرش MySQL که قبلاً ناقص بود (یک Gate با Timeout ۴۵ دقیقه‌ای لغو شده بود و دو Gate اجرا نشده بودند) با تشخیص ریشه‌ای (کندی DDL روی HDD) و اصلاح بدون تضعیف تست‌ها تکمیل شد: **هر سه MySQL Gate در ران `51021473944` با نتیجهٔ SUCCESS پاس شدند**. Cold Boot واقعی نیز در بامداد 2026-12-22 رخ داد و شواهد پس از بوت (بالا آمدن خودکار WSL، Docker، چهار Runner و اجرای Job واقعی پس از بوت) ثبت شد.

بخش‌های تأییدنشده یا نیازمند اقدام مالک به‌صراحت مشخص شده‌اند: Mac/UTM (عدم دسترسی)، اتصال واقعی گوشی OpenCode (نیاز به اسکن QR توسط مالک)، Notion (عدم دسترسی)، بالا آمدن سرویس OpenCode توسط Task در Cold Boot (اثبات نشده)، و Merge/پذیرش PRها (نیازمند تأیید انسانی).

## ۲. وضعیت اولیه و وضعیت نهایی

| بخش | وضعیت اولیه (شروع مأموریت) | وضعیت نهایی (2026-12-22) |
| --- | --- | --- |
| MSI / WSL2 / Docker | فعال؛ بعضی تنظیمات از گزارش‌ها بدون تأیید مجدد | تأییدشده با شواهد مستقیم |
| چهار Runner MSI | آنلاین؛ Job واقعی روی هر چهار مخزن ثبت شده بود | تأییدشده؛ Job پس از Cold Boot هم اجرا شد |
| WSL Isolation | تنظیمات اعمال شده بود، اما ادعای «آزاد بودن `/mnt/c`» با `ls` اشتباه بررسی شده بود | تأییدشده با `findmnt`؛ `/mnt/c` دایرکتوری خالی است نه Mount |
| Autostart (S4U) | تسک‌ها ساخته شده بودند؛ Cold Boot اثبات نشده بود | Cold Boot واقعی 2026-12-22 تأیید شد (CI)؛ سرویس OpenCode توسط Task اثبات نشد |
| MySQL (سه Gate) | Gate 1 با Timeout لغو شده؛ Gate 2 و 3 اجرا نشده | **هر سه Gate SUCCESS** در run `51021473944` |
| OpenCode Service | روی Loopback فعال؛ تونل تست‌شده اما Host اشتباه گزارش شده بود | تأییدشده؛ فرمت Host دو Label دارد؛ `/api/session` بدون احراز هویت = 401 |
| اتصال واقعی گوشی | انجام نشده | انجام نشده — نیازمند مالک |
| Mac / UTM | Runner مک آفلاین؛ بدون `linux-ci` | بدون تغییر — عدم دسترسی در این نشست |
| PRها / Issueها | باز و در انتظار بازبینی | شواهد جدید به Issue #295، #286 و PR #43 اضافه شد؛ هیچ Merge انجام نشد |
| مستندات GitHub | سند Checkpoint + چند PR | سند عملیاتی جدید + همین گزارش نهایی + آدندوم تاریخ‌دار |
| Notion | به‌روزرسانی نشده | به‌روزرسانی نشده — ابزار/دسترسی موجود نیست؛ متن آماده ارائه شد |

## ۳. اقدامات قبلی ChatGPT که بررسی و تأیید شده‌اند

- معماری چهار Runner repository-scoped روی یک میزبان MSI با لیبل‌های `linux-ci` + `msi` + نام مخزن: با API گیت‌هاب تأیید شد (Runner IDها، نام‌ها و لیبل‌ها در بخش ۷).
- جداسازی WSL: `/etc/wsl.conf` شامل `systemd=true`، `default=ciadmin`، `[automount] enabled=false`، `[interop] enabled=false`، `appendWindowsPath=false`؛ هیچ Mount از نوع drvfs/9p به‌جز `drivers` readonly وجود ندارد.
- پاک‌سازی `.path`های چهار Runner به PATH فقط لینوکسی و تأیید محیط واقعی هر چهار `Runner.Listener` از `/proc/<pid>/environ`.
- سرویس‌های systemd چهار Runner فعال/Enabled با Drop-in依赖 به `docker.service`.
- Docker Engine `29.1.3` فعال و Enabled.
- استفاده از Image آینه‌ای ECR برای MySQL (`public.ecr.aws/docker/library/mysql:8.4`) و `--health-start-period=5m` برای Cold Init کند روی HDD.
- اجرای موفق Job واقعی روی هر چهار Runner (بخش ۸) و استقلال آن‌ها از هم.
- ثبت تسک‌های S4U با بوت‌تریگر مخفی و حذف تسک‌های قدیمی (`Telar-WSL-Ubuntu-Autostart` و `Telar-S4U-Probe` دیگر وجود ندارند).
- 저장 `OpenCode` روی `127.0.0.1:28894` با `serve --service`.

## ۴. اقدامات قبلی ChatGPT/OpenCode که اصلاح یا جایگزین شده‌اند

1. **ادعای «تونل `https://...opentunnel.xyz` (یک Label) HTTP 200 برگرداند»:** نادرست بود؛ Host عمومی دو Label دارد: `https://<route>.<second-label>.opentunnel.xyz/<one-time-path>`. تست مجدد با Host صحیح انجام شد (بخش ۱۷).
2. **ادعای «`ls /mnt/c` ناموفق است پس Mount وجود ندارد»:** روش بررسی اشتباه بود؛ دایرکتوری‌های خالی `/mnt/c` تا `/mnt/g` باقی مانده‌اند و `ls` موفق می‌شود. معیار درست `findmnt`/`/proc/mounts` است؛ پس از جداسازی فقط Mount خواندنی `drivers` (9p) وجود دارد.
3. **ادعای «ربات ۵ تستی idempotency»:** تعداد واقعی تست‌های این کلاس ۴ است (۲۲ Assertion).
4. **تسک قدیمی `Telar-WSL-Ubuntu-Autostart` (AtLogOn/Interactive):** با معماری S4U جایگزین و حذف شد؛ Taskهای فعلی `Telar-WSL-Ubuntu-Developer-Autostart` و `Telar-OpenCode-Service-Autostart` هستند.
5. **«لغو ران 50761977645 به‌علت WSL Poweroff»:** ریشهٔ آن Timeout داخلی خود Workflow (`timeout-minutes: 45`) بود، نه قطع WSL (لغو 08:54Z قبلی ناشی از Poweroff بود).
6. **ادعای «OpenCode Service در Cold Boot توسط Task S4U بالا می‌آید»:** هنوز اثبات نشده (بخش ۱۳ و ۱۸).

## ۵. اقدامات OpenCode که مستقلاً تأیید شده‌اند

- سرویس `opencode-cli.exe serve --service` روی `127.0.0.1:28894` در حال شنود است (در زمان گزارش PID `5724`، شروع 12:32:55 محلی).
- فایل `service.json` فقط شامل دو کلید است: `password` (طول 43) و `remote.route` (طول 16)؛ مقادیر ثبت نشدند.
- تونل عمومی روی HTTPS پاسخ می‌دهد: صفحهٔ Root = HTTP 200 (صفحهٔ ورود)؛ `/api/session` بدون احراز هویت = HTTP 401؛ لینک Pairing یک‌بارمصرف = JSON 200 و انقضای ۵ دقیقه.
- `OpenCode-Mobile-Pair.cmd` روی دسکتاپ وجود دارد و `pair --remote --yes` را اجرا می‌کند (یک لینک + QR با اعتبار ۵ دقیقه).

## ۶. اقدامات جدید انجام‌شده در این مأموریت

1. بازتولید ریشه‌ای Hang تست‌های MySQL روی رانر: اندازه‌گیری `CREATE TABLE` روی HDD (۲٫۶۵–۳٫۴۶ ثانیه)، `migrate:fresh` بیش از ۲۶۶ ثانیه، Cold Init کانتینر ۲۶۴ ثانیه.
2. آزمون `tmpfs`: MySQL آماده در ۱۵ ثانیه، `CREATE TABLE` ۸۷–۹۲ میلی‌ثانیه، `migrate:fresh` ۳ ثانیه.
3. اجرای دستی هر سه MySQL Gate روی رانر با `tmpfs`: هر سه PASS.
4. Commit `cf9f575` در شاخهٔ `security/remediate-composer-advisories`: افزودن `--tmpfs /var/lib/mysql:rw,size=1500m` به سرویس MySQL و افزایش `timeout-minutes` از ۴۵ به ۶۰؛ بدون تغییر هیچ تست/گروه/Filter/Assertion و بدون Commit کردن `composer.lock`.
5. اجرای واقعی Workflow در GitHub: run **`51021473944`** با نتیجهٔ **SUCCESS** و پاس شدن هر سه Gate.
6. تأیید Cold Boot واقعی (بوت 12:21:44 محلی، اجرای خودکار تسک‌ها 12:22:52، بالا آمدن WSL 12:27:16، آنلاین بودن Docker و چهار Runner، و اجرای همین run پس از بوت).
7. نوشتن سند عملیاتی `docs/msi-wsl-ci-runner-operations-2026-12-21.md`.
8. افزودن آدندوم تاریخ‌دار 2026-12-22 به `docs/workstation-readiness-and-private-ci-2026-12-19.md`.
9. نوشتن همین گزارش نهایی، به‌روزرسانی PR #43 و ثبت شواهد در Issue #295 و Issue #286.
10. اعتبارسنجی مستندات با `python3 scripts/validate_docs.py` در WSL.

## ۷. وضعیت هر چهار Runner

| مخزن | نام Runner | ID | لیبل‌ها (طبق GitHub) | سرویس systemd | وضعیت |
| --- | --- | --- | --- | --- | --- |
| `telar-lab/otragh` | `msi-wsl-otragh` | 22 | `self-hosted, Linux, X64, otragh, telar-msi, linux-ci, msi` | `actions.runner.telar-lab-otragh.msi-wsl-otragh.service` | online؛ Job پس از بوت اجرا شد |
| `telar-lab/engineering-system` | `msi-wsl-engineering-system` | 21 | `self-hosted, Linux, X64, linux-ci, msi, engineering-system` | `actions.runner.telar-lab-engineering-system.msi-wsl-engineering-system.service` | online؛ Active/Enabled |
| `telar-lab/hossein-mahdavi-services` | `msi-wsl-hossein-mahdavi-services` | 21 | `self-hosted, Linux, X64, linux-ci, msi, hossein-mahdavi-services` | `actions.runner.telar-lab-hossein-mahdavi-services.msi-wsl-hossein-mahdavi-services.service` | online؛ Active/Enabled |
| `telar-lab/sania-elevator-platform` | `msi-wsl-sania-elevator-platform` | 2 | `self-hosted, Linux, X64, linux-ci, msi, sania-elevator-platform` | `actions.runner.telar-lab-sania-elevator-platform.msi-wsl-sania-elevator-platform.service` | online؛ Active/Enabled |

نکته: ID رانر در GitHub در هر مخزن مستقل شمارش می‌شود؛ برابر بودن ID ۲۱ در دو مخزن، تعارض نیست. رانر مک `telar-private-ci-otragh` (ID 21 در مخزن otragh) ماشین جداگانه است و آفلاین است (بخش ۱۹).

## ۸. شواهد Workflowهای واقعی

| مخزن | PR / شاخه | Commit | Run | زمان (UTC) | رانر | نتیجه |
| --- | --- | --- | --- | --- | --- | --- |
| engineering-system | PR #44 | `263de2620c` | `50778109653` | 2026-12-21 10:14:38–10:15:01 | `msi-wsl-engineering-system` | SUCCESS |
| hossein-mahdavi-services | PR #61 | `e35d75537f` (Workflow)، `4d2edbd5fe` (نهایی) | `50778117306` و `50778828916` | 10:14:39–10:16:41 و 10:18:43–10:19:03 | `msi-wsl-hossein-mahdavi-services` | SUCCESS (هر دو) |
| sania-elevator-platform | PR #6 | `967e4f5d73` و `d4dada282c` | `50778375169`، `50778930361`، `50778930801` | 10:16:24–10:16:47، 10:19:18–10:19:35، 10:19:54 | `msi-wsl-sania-elevator-platform` | SUCCESS (هر سه) |
| otragh | PR #296 | `0e886ebd79` | `50779829521` | 10:24:38–10:25:17 | `msi-wsl-otragh` | SUCCESS |
| otragh | شاخهٔ `security/remediate-composer-advisories` (بدون PR) | **`cf9f575646c58e37804aef85919e2ff812e142cd`** | **`51021473944`** | **2026-12-22 09:23:51–09:32:20** | `msi-wsl-otragh` | **SUCCESS — هر سه MySQL Gate** |

توجه: ران‌های ستون‌های PR #44، #61، #6، #296 قبل از آخرین تغییرات (تمدید آدندوم) اجرا شده‌اند اما پس از تغییر PATH/Restart سرویس‌ها بوده‌اند؛ Run `51021473944` پس از Cold Boot روی نسخهٔ فعلی سرویس‌ها اجرا شد و قوی‌ترین شاهد فعلی است. Job ID ران آخر: `157522296083`. لاگ کامل در `C:\Users\Ideal\AppData\Local\Temp\opencode\run-51021473944.log` (۴۳۸٬۲۳۶ بایت).

## ۹. گزارش کامل WSL Isolation

- `/etc/wsl.conf` (خوانده‌شده در 2026-12-22):

```ini
[boot]
systemd=true

[user]
default=ciadmin

[automount]
enabled=false

[interop]
enabled=false
appendWindowsPath=false
```

- خروجی `findmnt -t 9p,drvfs`: تنها `drivers` روی `/usr/lib/wsl/drivers` با گزینهٔ `ro`؛ هیچ Mount از `/mnt/c`..`/mnt/g` وجود ندارد.
- `/mnt/c` دایرکتوری خالی (`ls -A` = صفر ورودی) است؛ دایرکتوری‌های خالی `/mnt/c`..`/mnt/g` به‌عنوان اثر باقی‌ماندهٔ قبل از Isolation وجود دارند و باید با `findmnt` بررسی شوند نه `ls`.
- PATH چهار `Runner.Listener` (PIDهای ۹۲۰–۹۲۳ در زمان بررسی): `/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/snap/bin`.
- فایل‌های `.path` چهار رانر به همان مقدار پاک‌سازی شده‌اند (`644`, مالک `telar-runner:telar-runner`).
- اجرای `cmd.exe`/`powershell.exe` از داخل WSL ناممکن است (`interop_cmds_unavailable`).
- کاربر رانر `telar-runner` (UID 1001) بدون sudo و عضو گروه `docker` است؛ این یعنی دسترسی Docker معادل Root در VM است و به همین دلیل دامنهٔ استفاده محدود به کد خصوصی قابل‌اعتماد است.

## ۱۰. گزارش Docker و systemd

- `docker.service`: active/enabled؛ `containerd`: active؛ Docker Engine `29.1.3`؛ Compose `2.40.3`.
- یونیت‌های Runner: `Restart=always`، `RestartSec=10` و Drop-in با `After=docker.service` و `Wants=docker.service`.
- در زمان گزارش: هر چهار یونیت `active` و `enabled`.
- کانتینرهای باقی‌مانده در زمان بررسی: `msi-mysql-diagnostic` (Exited، ۲۴ ساعت قبل)؛ کانتینرهای موقت آزمایشی (`msi-ci-mysql-verify`، `msi-ci-mysql-tmpfs`، کانتینر سرویس Run) حذف/متوقف شدند. هیچ کانتینر فعالی Port 3306 را نگه نمی‌دارد.
- Imageهای موجود: `public.ecr.aws/docker/library/mysql:8.4` (`2eefa3710282`, 1.1GB) و `ghcr.io/stefanprodan/podinfo:latest`.
- فضای دیسک WSL: `/dev/sdd` 1007G با ۸٫۵–۹٫۲G مصرفی.

## ۱۱. گزارش Resource Limits

| منبع | مقدار تأییدشده |
| --- | --- |
| `.wslconfig` | `processors=6`، `swap=2GB`، `autoMemoryReclaim=gradual` |
| داخل WSL | `nproc=6`، RAM کل 3.8 GiB، Swap 2.0 GiB |
| RAM آزاد ویندوز | حدود 0.70–1.76 GB در نمونه‌گیری‌های مختلف |
| فضای C: | حدود ۲۳٫۷–۲۷ GB آزاد از 132 GB |
| Load WSL | حول 1.3–2.5 در زمان تست‌ها |
| فشار I/O | `some avg10≈50%`، `full avg10≈49%` روی HDD → محدودیت اصلی |

نتیجه: اجرای هم‌زمان چند Job سنگین روی این میزبان امن نیست؛ سیاست «حداکثر یک Job سنگین» مستند شد. راه‌حل MySQL (tmpfs) مصرف RAM کانتینر را محدود (چند صد مگابایت) نگه می‌دارد و Init را از ۲۶۴ به ۱۵ ثانیه کاهش می‌دهد.

## ۱۲. گزارش Scheduled Tasks و Autostart

| Task | Principal | LogonType | Trigger | Hidden | وضعیت 2026-12-22 12:58 |
| --- | --- | --- | --- | --- | --- |
| `Telar-WSL-Ubuntu-Developer-Autostart` | `DESKTOP-GNMT8VB\Ideal` | S4U | AtStartup + Restart | True | `Running`، `LastRun=12:22:52`، `LastTaskResult=267009` |
| `Telar-OpenCode-Service-Autostart` | `DESKTOP-GNMT8VB\Ideal` | S4U | AtStartup + Restart | True | `Ready`، `LastRun=12:22:52`، `LastTaskResult=0` |

- Taskهای قدیمی `Telar-WSL-Ubuntu-Autostart` و `Telar-S4U-Probe` وجود ندارند.
- Wrapper سرویس OpenCode: `C:\Users\Ideal\Documents\OpenCode-Backups\2026-12-21\start-opencode-service.ps1`؛ اگر Port 28894 مشغول باشد خارج می‌شود (لاگ `C:\Users\Ideal\.local\state\opencode\autostart-service.log` در 12:42:50: `service already listening on 28894; exiting`).
- نکتهٔ مهم: در Cold Boot 2026-12-22، Taskها در 12:22:52 اجرا شدند، اما پروسهٔ شنود فعلی OpenCode (PID 5724، Session 1، شروع 12:32:55، مسیر `AppData\Roaming\rune-opencode.stable\cli\...`) از Session تعاملی آغاز شده است؛ پس «بالا آمدن OpenCode در بوت توسط S4U بدون لاگین» اثبات نشده و باید در یک بوت بعدی با لاگین‌نکردن تا زمان بررسی تأیید شود.

## ۱۳. نتایج واقعی Cold Boot

- خاموشی کامل: رویداد System `1074` در 2026-12-21 15:38:14 محلی (پس از Restart 15:28).
- بوت میزبان: `LastBootUpTime = 2026-12-22 12:21:44` محلی.
- تسک‌ها: هر دو در 12:22:52 محلی اجرا شدند (بدون اجرای دستی).
- WSL: `uptime -s = 2026-12-22 12:27:16` محلی؛ بدون اجرای دستی `wsl`.
- Docker/containerd: active؛ چهار یونیت Runner: active/enabled؛ هر چهار رانر در GitHub آنلاین.
- Isolation و PATH پس از بوت بازبینی شد و بدون تغییر بود.
- Job واقعی پس از بوت: run `51021473944` روی `msi-wsl-otragh` در 09:23:56Z–09:32:20Z با SUCCESS.
- محدودیت ثبت‌شده: کاربر Windows پس از بوت وارد شد؛ عملکرد S4U مستقل از لاگین است و Taskها پیش از هر اقدام دستی اجرا شدند. «OpenCode پیش از لاگین» اثبات نشده (بخش ۱۲).

نتیجه: معیار Cold Boot برای پشتهٔ CI/WSL/Docker/Runnerها **تأییدشده** است؛ برای OpenCode S4U **نیازمند آزمون بوت بعدی** است.

## ۱۴. گزارش سه MySQL Gate

ران: [https://github.com/telar-lab/otragh/actions/runs/51021473944](https://github.com/telar-lab/otragh/actions/runs/51021473944) — Job `Resolve patched Composer dependencies` (ID `157522296083`) — Runner `msi-wsl-otragh` روی `DESKTOP-GNMT8VB` — Commit `cf9f575646c58e37804aef85919e2ff812e142cd` — نتیجهٔ نهایی `success` در `2026-12-22T09:32:20Z`.

| استپ | زمان (UTC) | نتیجه |
| --- | --- | --- |
| Initialize containers (MySQL 8.4.13 + tmpfs) | 09:24:09–09:27:27 | SUCCESS — `mysql service is healthy.` (Pull حدود ۲٫۵ دقیقه + Init صحیح) |
| Resolve patched dependency graph (`composer update --with-all-dependencies`) | 09:27:39–09:30:09 | SUCCESS — `No security vulnerability advisories found.` |
| Validate lockfile and dependency security | 09:30:09–09:30:16 | SUCCESS |
| Non-MySQL PHPUnit (`--exclude-group=mysql`) | 09:30:25–09:30:56 | SUCCESS — **397 passed (2386 assertions)**، 31.43s |
| Gate 1: MySQL/InnoDB idempotency key storage and replay | 09:30:56–09:31:39 | **SUCCESS — 4 passed (22 assertions)**، 42.43s |
| Gate 2: MySQL/InnoDB payment reservation concurrency | 09:31:39–09:31:55 | **SUCCESS — 1 passed (9 assertions)**، 15.35s |
| Gate 3: MySQL-backed Admin session cookie persistence (2 تست Filter شده) | 09:31:55–09:32:01 | **SUCCESS — 2 passed (14 assertions)**، 4.92s |
| Stop containers | 09:32:02–09:32:14 | SUCCESS |

ریشه‌یابی و اصلاح:

- در ران قبلی `50761977645` (2026-12-21) کانتینر MySQL سالم بود، `composer update` و `composer audit` و ۳۹۷ تست غیرMySQL پاس شدند، اما Gate 1 از 11:19:27Z تا 11:58:06Z هیچ خروجی نداد و با Timeout 45 دقیقه‌ای خود Workflow لغو شد؛ Gate 2 و 3 اجرا نشدند.
- بازتولید در 2026-12-22: دیسک WSL مکانیکی است (`ROTA=1`)؛ با DataDir روی HDD هر `CREATE TABLE` بین ۲٫۶۵ تا ۳٫۴۶ ثانیه، هر Migration ۶ تا ۴۲ ثانیه و یک `migrate:fresh` بیش از ۲۶۶ ثانیه طول کشید. چون هر کلاس تست MySQL از `DatabaseMigrations` استفاده می‌کند (Migration تازه پیش از هر تست)، Gates در Timeout 45 دقیقه‌ای جا نمی‌شدند.
- اصلاح (Commit `cf9f575`): سرویس MySQL موقت با `--tmpfs /var/lib/mysql:rw,size=1500m` و Timeout 60 دقیقه. نتیجه: آماده‌سازی MySQL ۱۵ ثانیه (قبلاً ۲۶۴)، `CREATE TABLE` ۸۷–۹۲ میلی‌ثانیه، `migrate:fresh` ۳ ثانیه. هیچ تست، Filter، Group یا Assertion تغییر نکرد و `composer.lock` Commit نشد.

## ۱۵. وضعیت Issue #295

- وضعیت: **OPEN** (باز می‌ماند).
- کامنت شواهد با نتایج ران `51021473944`، Commit `cf9f575`، تفکیک خطای زیرساخت از تست، و توضیح ریشه‌ای اضافه شد.
- دلیل باز ماندن: معیار پذیرش Issue حل آسیب‌پذیری‌ها از طریق Commit کردن Lockfile و بازبینی/ادغام PR است؛ در این مأموریت Lockfile عمداً Commit نشد و فقط شواهد پذیرش MySQL ثبت شد. اقدام باقی‌مانده: بازبینی و Commit کردن `composer.lock` در PR و ادغام پس از تأیید مالک.

## ۱۶. وضعیت PRهای مرتبط

| PR | مخزن | شاخه | Head (قبل از Commit مستندات) | Draft | Merge State | وضعیت |
| --- | --- | --- | --- | --- | --- | --- |
| #43 | engineering-system | `docs/msi-workstation-readiness-2026-12-19` | `374dc25` + Commit جدید مستندات | بله | UNSTABLE (به‌دلیل Check قدیمی) | باز؛ شواهد جدید اضافه شد؛ Check ناموفق زیرساختی است نه خطای محتوا (Job روی `ubuntu-latest` در ۷ ثانیه پیش از اجرای هر Step شکست خورد؛ اعتبارسنجی واقعی در WSL پاس شد) |
| #44 | engineering-system | `ci/docs-quality-self-hosted-2026-12-21` | `263de2620c` | خیر | CLEAN | باز؛ منتظر تأیید مالک |
| #41 | engineering-system | `docs/pol-20-agent-api-efficiency` | `cf68e4c2da` | خیر | UNSTABLE | باز؛ خارج از دامنهٔ این مأموریت |
| #61 | hossein-mahdavi-services | `ci/docs-quality-self-hosted-2026-12-21` | `4d2edbd5fe` | خیر | UNSTABLE | باز؛ Check `Vercel` نامرتبط با Runner و جداگانه ثبت شده؛ منتظر تأیید مالک |
| #6 | sania-elevator-platform | `ci/self-hosted-runner-smoke-2026-12-21` | `d4dada282c` | خیر | CLEAN | باز؛ منتظر تأیید مالک |
| #296 | otragh | `ci/runner-smoke-msi-2026-12-21` | `0e886ebd79` | خیر | CLEAN | باز؛ منتظر تأیید مالک |

هیچ PR ادغام نشد، هیچ شاخهٔ پیش‌فرض تغییر نکرد و هیچ PR موازی ساخته نشد. شاخهٔ `security/remediate-composer-advisories` (Head `cf9f575`) هنوز PR ندارد؛ طبق تصمیم مأموریت فقط شواهد ثبت شد.

## ۱۷. بررسی امنیت OpenCode Mobile

| کنترل | نتیجه |
| --- | --- |
| Bind | فقط روی Loopback `127.0.0.1:28894` (PID 5724) |
| انتشار عمومی | فقط از طریق تونل OpenTunnel؛ بدون باز کردن Port در Router |
| احراز هویت | `/api/session` بدون احراز هویت = HTTP 401؛ Root = صفحهٔ ورود (200)؛ رمز در `service.json` (ثبت نشد) |
| لینک Pairing | یک‌بارمصرف، انقضای ۵ دقیقه، خروجی JSON 200 |
| فرمت Host تونل | `https://<route>.<second-label>.opentunnel.xyz/<one-time-path>` (دو Label) |
| افشای اسرار | هیچ لینک/QR/رمز/Route در مخازن، مستندات، Issueها یا این گزارش ثبت نشد |
| محافظ اجرای دوباره | Wrapper اگر Port مشغول باشد خارج می‌شود (شاهد در لاگ 12:42:50) |

ریسک باقی‌مانده: تونل عمومی ذاتاً به صفحهٔ ورود متکی است؛ توصیه می‌شود لینک‌های Pairing فقط به‌صورت مستقیم به مالک نمایش داده شوند و در صورت عدم استفاده، سرویس Remote غیرفعال شود.

## ۱۸. وضعیت اتصال گوشی واقعی

**NOT VERIFIED** — اتصال واقعی از گوشی انجام نشده است. دلیل: نیازمند حضور مالک برای اجرای `OpenCode-Mobile-Pair.cmd` و اسکن QR/لینک ظرف ۵ دقیقه است. مراحل آماده: اجرای فایل روی MSI، باز کردن OpenCode روی گوشی و Pair کردن، بررسی زنده بودن نشست و تغییر شبکهٔ موبایل. این مورد در فهرست کارهای نیازمند مالک (بخش ۳۰) ثبت شده است.

## ۱۹. وضعیت Mac/UTM و Runner مک

- شواهد موجود (از Issue #286 و گزارش‌های قبلی): macOS 11.7.11، Core i7-4770HQ، UTM 4.7.5؛ VM اصلی `Telar-Private_CI`؛ Backup `telar-private-ci-backup-2026-12-20.utm`؛ Clone آزمایشی `Telar-Private-CI-TSC-Test`؛ Clone با `-cpu Haswell,+invtsc` و `hpet=on` تا `tsc-early` بوت شد و ۱۲ دقیقه و ۴۸ ثانیه پایدار ماند؛ Host دارای Invariant TSC است؛ مسیر AppleScript پورت Serial در UTM شکست می‌خورد (utmapp/UTM #7460) اما Input Automation کار می‌کند.
- وضعیت فعلی: Runner مک `telar-private-ci-otragh` (ID 21) **offline** با لیبل‌های `self-hosted, Linux, X64, otragh` (بدون `linux-ci`). در این نشست هیچ دسترسی به Mac وجود نداشت؛ هیچ تغییر یا ادعای جدیدی ثبت نشد.
- کارهای باقی‌مانده برای نشست با دسترسی Mac: تفکیک VM اصلی از Clone، بررسی CPU Model/شبکه، طراحی `launchd` برای اجرای UTM/VM در Login و `pmset` برای جلوگیری از خواب، افزودن لیبل `linux-ci` و برچسب مخزن، اجرای Smoke واقعی روی مک، و سپس PR بازبینی‌شده برای حذف Pinهای `telar-msi` در Workflowهای Otragh. Backup و VM اصلی نباید حذف یا جایگزین شوند. رمز Administrator در صورت نیاز فقط توسط مالک وارد شود و ذخیره نشود.

## ۲۰. وضعیت GitHub Documentation

- آدندوم 2026-12-22 به `docs/workstation-readiness-and-private-ci-2026-12-19.md` اضافه شد.
- سند جدید `docs/msi-wsl-ci-runner-operations-2026-12-21.md` ساخته شد.
- همین گزارش در `docs/TELAR-INFRASTRUCTURE-FINAL-ACCEPTANCE-REPORT-2026-12-21.md` ثبت شد.
- اعتبارسنجی با `python3 scripts/validate_docs.py` در WSL اجرا شد (نتیجه در بخش ۶/۲۹ Commit).
- کامنت‌های شواهد روی Issue #295 و Issue #286 و به‌روزرسانی متن PR #43 انجام شد.
- `docs/operations/SELF_HOSTED_CI_RUNNER_FA.md` (مربوط به PR #294) عمداً تغییر نکرد تا تعارض ایجاد نشود.

## ۲۱. وضعیت Notion Documentation

**به‌روزرسانی نشد.** در این محیط هیچ ابزار/MCP/توکن Notion وجود ندارد (متغیرهای محیطی `NOTION*` موجود نیستند و Scopeهای `gh` شامل `gist, read:org, repo, workflow` هستند). به‌جای ادعای به‌روزرسانی، متن آمادهٔ چسباندن در پیوست همین گزارش ارائه شده است. اقدام باقی‌مانده: مالک باید دسترسی Notion (Integration/Token) را در دسترس قرار دهد یا متن پیوست را در صفحهٔ مرکزی CI/CD درج کند.

## ۲۲. موارد شکست‌خورده و علت ریشه‌ای

| مورد | زمان | علت ریشه‌ای | تفکیک |
| --- | --- | --- | --- |
| Run `50749339527` (otragh) | 2026-12-21 | ۳۰ Advisory در ۹ پکیج Lockfile | شکست واقعی Audit (نه زیرساخت) |
| Run `50752038624` | 2026-12-21 | `403 Forbidden` دریافت `mysql:8.4` از Docker Hub | زیرساخت/شبکه — نه شکست تست MySQL |
| Run `50758404763` | 2026-12-21 | شکست در استپ `Initialize containers` (قبل از دسترسی به ECR/Health جدید) | زیرساخت — منسوخ با ران‌های بعدی |
| Run `50761977645` | 2026-12-21 | Timeout 45 دقیقه‌ای Workflow به‌علت DDL کند روی HDD | زیرساخت/منابع — نه شکست تست MySQL |
| بررسی اشتباه `/mnt/c` | — | استفاده از `ls` به‌جای `findmnt` | خطای روش بررسی، اصلاح شد |
| Check PR #43 (`50780122128`) | 2026-12-21 | Job روی `ubuntu-latest` در ۷ ثانیه و پیش از هر Step شکست خورد (بدون Log) | زیرساخت Runner میزبان — نه خطای محتوای مستندات |
| Job `Vercel` در PR #61 | 2026-12-21 | StatusContext نامرتبط با CI گیت‌هاب | خارج از دامنه، ثبت شد |

## ۲۳. موارد باقی‌مانده و علت انجام‌نشدن

| مورد | علت انجام‌نشدن | اقدام لازم |
| --- | --- | --- |
| اتصال واقعی گوشی OpenCode | نیازمند اسکن QR توسط مالک | مالک `OpenCode-Mobile-Pair.cmd` را اجرا و Pair کند |
| Mac/UTM و Runner مک | عدم دسترسی عملی به Mac در این نشست | نصب/باز کردن OpenCode روی Mac یا SSH امن |
| به‌روزرسانی Notion | نبود ابزار/توکن Notion | دسترسی Notion یا درج متن پیوست |
| Commit کردن `composer.lock` و بستن Issue #295 | طبق تصمیم مأموریت فقط شواهد ثبت شد | PR جداگانه برای Lockfile و ادغام با تأیید مالک |
| ادغام PRهای #43، #44، #61، #6، #296 | نیازمند بازبینی/تأیید انسانی | بازبینی و Merge توسط مالک |
| اثبات بالا آمدن OpenCode در بوت توسط S4U | در بوت 2026-12-22 پروسه از Session تعاملی آغاز شد | آزمون بوت بعدی بدون ورود تعاملی تا زمان بررسی |
| حذف Pinهای `telar-msi` در Workflowهای Otragh | نیازمند تأیید هم‌ارزی مک | پس از اجرای موفق Smoke روی Mac |

## ۲۴. ریسک‌های شناخته‌شده

1. **منابع محدود میزبان:** ۶ vCPU، ۳٫۸ GiB RAM و HDD مکانیکی؛ چند Job سنگین هم‌زمان می‌تواند OOM یا Timeout ایجاد کند.
2. **Docker Group = Root در VM:** هر کد اجراشده روی این رانرها عملاً Root داخل WSL دارد؛ دامنه باید محدود به کد خصوصی قابل‌اعتماد بماند.
3. **ذخیرهٔ Credential رانر:** فایل‌های `600` حاوی Credential مخزن در دایرکتوری رانر وجود دارد؛ نصب Runner باید محافظت‌شده بماند.
4. **تونل عمومی OpenCode:** امنیت به رمز سرویس و انقضای لینک متکی است؛ لینک‌ها نباید عمومی شوند.
5. **وابستگی به ECR:** Docker Hub روی این شبکه 403 می‌دهد؛ آینهٔ ECR باید حفظ شود و در صورت تغییر، Workflow به‌روزرسانی شود.
6. **تسک‌های S4U بدون رمز ذخیره‌شده:** برای Taskهای غیرکشنده (OpenCode) صحت رفتار در بوت باید در هر تغییر Windows/OpenCode دوباره بررسی شود.
7. **PR #43 با Check ناموفق میزبان:** تا زمانی که Workflow آن PR به رانر Self-Hosted هدایت نشود یا میزبان GitHub Actions در دسترس قرار نگیرد، Check قرمز باقی می‌ماند (خطای زیرساخت، نه محتوا).

## ۲۵. دستورات بازیابی و عیب‌یابی

### داخل WSL (با کاربر Root یا `ciadmin`)

```bash
# وضعیت سرویس‌ها
systemctl is-active docker
systemctl is-active containerd
for u in $(systemctl list-units --type=service --all --no-legend 'actions.runner.*' | awk '{print $1}'); do
  echo "$u $(systemctl is-active "$u") $(systemctl is-enabled "$u")"
done

# ری‌استارت امن (فقط وقتی هیچ Job فعالی نیست)
docker ps --format '{{.Names}} | {{.Status}}'
systemctl restart docker
systemctl restart actions.runner.telar-lab-otragh.msi-wsl-otragh.service

# Isolation
cat /etc/wsl.conf
findmnt -t 9p,drvfs || echo "no windows mounts"

# محیط Listener
for p in $(pgrep -f Runner.Listener); do echo "pid=$p $(tr '\0' '\n' < /proc/$p/environ | grep '^PATH=')"; done

# تست سالم بودن MySQL موقت (در صورت اجرا)
docker ps --format '{{.Names}} | {{.Status}}'
docker rm -f msi-ci-mysql-tmpfs 2>/dev/null
```

### ویندوز (PowerShell)

```powershell
foreach ($tn in 'Telar-WSL-Ubuntu-Developer-Autostart','Telar-OpenCode-Service-Autostart') {
  $t = Get-ScheduledTask -TaskName $tn
  $i = Get-ScheduledTaskInfo -TaskName $tn
  "$tn state=$($t.State) lastRun=$($i.LastRunTime) result=$($i.LastTaskResult)"
}
Start-ScheduledTask -TaskName 'Telar-WSL-Ubuntu-Developer-Autostart'   # فقط در صورت نیاز
wsl.exe -d Ubuntu -- systemctl is-active docker
Get-Content "$env:USERPROFILE\.local\state\opencode\autostart-service.log" -Tail 20
```

### گیت‌هاب

```powershell
gh run list --repo telar-lab/otragh --branch security/remediate-composer-advisories --limit 5
gh run view 51021473944 --repo telar-lab/otragh --log
```

## ۲۶. تصمیم‌های فنی نهایی

1. **یک رانر repository-scoped به‌ازای هر مخزن روی یک میزبان WSL2** با لیبل‌های `linux-ci` + `msi` + نام مخزن؛ رانر مک در صورت افزوده‌شدن `linux-ci` + نام مخزن می‌گیرد بدون `msi`.
2. **مسیریابی استاندارد:** `runs-on: [self-hosted, linux-ci, <repository-name>]`. Pinهای `telar-msi` در Otragh تا تأیید هم‌ارزی مک حفظ می‌شوند.
3. **Isolation:** automount/interop/appendWindowsPath خاموش؛ `/mnt` صرفاً دایرکتوری‌های خالیِ باقی‌مانده؛ `.path`ها فقط لینوکسی.
4. **Autostart:** S4U (بدون رمز ذخیره‌شده) + بوت‌تریگر مخفی + `MultipleInstances=IgnoreNew` + Restart؛ Taskهای قدیمی حذف شدند.
5. **MySQL Acceptance:** ران مجدد Workflow `composer-security-remediation` با سه Gate دست‌نخورده؛ بدون Commit کردن Lockfile و بدون PR برای آن در این مأموریت؛ Issue #295 باز می‌ماند.
6. **اصلاح HDD:** DataDir موقت MySQL روی `tmpfs` و Timeout 60 دقیقه به‌جای 45؛ هیچ تستی حذف/تضعیف نشد.
7. **مستندات:** سند عملیاتی جدا + آدندوم تاریخ‌دار روی PR #43؛ عدم ایجاد PR موازی؛ عدم ویرایش `SELF_HOSTED_CI_RUNNER_FA.md` به‌علت تعارض با PR #294.
8. **امنیت:** هیچ Secret در گزارش‌ها ثبت نمی‌شود؛ لینک/QR تونل فقط به مالک نمایش داده می‌شود؛ Notion تا زمان دسترسی فقط متن آماده دارد.

## ۲۷. جدول نهایی معیارهای پذیرش

| بخش | معیار | وضعیت | شاهد |
| --- | --- | --- | --- |
| MSI | سرویس‌ها و زیرساخت پایدار و مستند | ✅ تأییدشده | بخش‌های ۷–۱۲؛ سند عملیاتی |
| چهار Runner | مستقل، Online و Job واقعی موفق | ✅ تأییدشده | بخش ۷ و ۸؛ Runهای `50778109653`، `50778117306`، `50778828916`، `50778375169`، `50778930361`، `50778930801`، `50779829521`، `51021473944` |
| WSL Isolation | تنظیمات و محیط مؤثر تأییدشده | ✅ تأییدشده | بخش ۹؛ `findmnt`، `/proc/<pid>/environ`، `/etc/wsl.conf` |
| Docker | فعال، پایدار و قابل استفاده توسط Runner | ✅ تأییدشده | بخش ۱۰؛ `is-active` و اجرای Jobها |
| منابع | محدودیت‌های مؤثر بررسی‌شده | ✅ تأییدشده | بخش ۱۱؛ `.wslconfig`، `nproc`، `free`، فشار I/O |
| Autostart | رفتار خودکار پس از Login/Boot | ✅ برای CI / ⚠️ برای OpenCode | بخش ۱۲–۱۳ |
| Cold Boot | فقط پس از آزمایش واقعی تأییدشده | ✅ تأییدشده (CI) / ⚠️ OpenCode | بوت 2026-12-22 12:21:44 + Run `51021473944` |
| MySQL | هر سه Gate با شواهد موفق | ✅ تأییدشده | بخش ۱۴؛ Run `51021473944` |
| OpenCode | سرویس و امنیت بررسی‌شده | ✅ تأییدشده (سرویس/امنیت) | بخش ۱۷ |
| Mobile | اتصال واقعی یا وضعیت شفاف | ⚠️ NOT VERIFIED (نیازمند مالک) | بخش ۱۸ |
| Mac | وضعیت واقعی و تحویل دقیق | ⚠️ بدون دسترسی / تحویل آماده | بخش ۱۹؛ Issue #286 |
| GitHub | PRها، Issueها و شواهد هماهنگ | ✅ تأییدشده | بخش ۱۵–۱۶، ۲۰ |
| Notion | اسناد و تصمیم‌ها به‌روز | ❌ انجام‌نشد (بدون دسترسی) | بخش ۲۱ + پیوست |
| گزارش نهایی | جامع، فارسی و قابل ممیزی | ✅ همین سند | — |

## ۲۸. لینک تمام PRها، Issueها، Workflowها و مستندات

- PR #43: https://github.com/telar-lab/engineering-system/pull/43
- PR #44: https://github.com/telar-lab/engineering-system/pull/44
- PR #41: https://github.com/telar-lab/engineering-system/pull/41
- PR #61: https://github.com/telar-lab/hossein-mahdavi-services/pull/61
- PR #6: https://github.com/telar-lab/sania-elevator-platform/pull/6
- PR #296: https://github.com/telar-lab/otragh/pull/296
- Issue #295: https://github.com/telar-lab/otragh/issues/295
- Issue #286: https://github.com/telar-lab/otragh/issues/286
- Run `51021473944`: https://github.com/telar-lab/otragh/actions/runs/51021473944
- Run `50761977645`: https://github.com/telar-lab/otragh/actions/runs/50761977645
- Run `50779829521`: https://github.com/telar-lab/otragh/actions/runs/50779829521
- Run `50778109653`: https://github.com/telar-lab/engineering-system/actions/runs/50778109653
- Run `50778117306`: https://github.com/telar-lab/hossein-mahdavi-services/actions/runs/50778117306
- Run `50778828916`: https://github.com/telar-lab/hossein-mahdavi-services/actions/runs/50778828916
- Run `50778375169`: https://github.com/telar-lab/sania-elevator-platform/actions/runs/50778375169
- Run `50778930361`: https://github.com/telar-lab/sania-elevator-platform/actions/runs/50778930361
- Run `50778930801`: https://github.com/telar-lab/sania-elevator-platform/actions/runs/50778930801
- Check ناموفق PR #43: https://github.com/telar-lab/engineering-system/actions/runs/50780122128
- مستند Checkpoint: `docs/workstation-readiness-and-private-ci-2026-12-19.md`
- سند عملیاتی: `docs/msi-wsl-ci-runner-operations-2026-12-21.md`
- سیاست هزینه/مسیریابی: `docs/30-github-usage-and-ci-cost-control.md`

## ۲۹. Commit SHA و Timestamp تغییرات

| تاریخ/زمان (UTC) | مخزن/شاخه | Commit | توضیح |
| --- | --- | --- | --- |
| 2026-12-21 09:xx | `otragh` / `security/remediate-composer-advisories` | `18885e7a626b436b2df1e0989c62617d1e62a7ac` | ECR mirror + health-start-period 5m (قبلی) |
| 2026-12-21 10:26:41 | `engineering-system` / `docs/...` (PR #43) | `374dc25254e0de7548ddc802334859325bf1b26d` | آدندوم 2026-12-21 |
| 2026-12-22 09:23:51 | `otragh` / `security/remediate-composer-advisories` | `cf9f575646c58e37804aef85919e2ff812e142cd` | tmpfs MySQL + timeout 60؛ ران `51021473944` روی همین Commit |
| 2026-12-22 | `engineering-system` / `docs/msi-workstation-readiness-2026-12-19` | `57454323223473f6377192e427fbefc5967c8b4d` | آدندوم 2026-12-22، سند عملیاتی، همین گزارش (HEAD نهایی PR #43 در GitHub) |

اعتبارسنجی مستندات: `python3 scripts/validate_docs.py` در WSL پس از افزودن فایل‌ها (نتیجهٔ موفق، خروجی در کامنت PR #43/CHAT گزارش شده است).

## ۳۰. فهرست دقیق کارهایی که هنوز به حضور یا تأیید مالک نیاز دارند

1. **اتصال واقعی گوشی OpenCode:** اجرای `C:\Users\Ideal\Desktop\OpenCode-Mobile-Pair.cmd` و اسکن QR/لینک ظرف ۵ دقیقه؛ سپس تأیید زنده بودن نشست. (حضور مالک — بدون Secret در گزارش)
2. **دسترسی Mac:** نصب/باز کردن OpenCode روی Mac یا فراهم کردن SSH امن (بدون Port Forwarding)؛ در ادامه، ورود رمز Administrator فقط توسط مالک برای `launchd`/`pmset`.
3. **Notion:** فراهم کردن Integration/توکن یا درج دستی متن پیوست در صفحهٔ مرکزی زیرساخت CI/CD.
4. **Commit کردن `composer.lock` و بستن Issue #295:** بازبینی Lockfile پچ‌شده (خروجی Artifact ران `51021473944`)، ایجاد PR و ادغام با تأیید مالک.
5. **بازبینی و Merge PRهای #43 (Draft)، #44، #61، #6، #296:** تصمیم و تأیید انسانی؛ هیچ Merge خودکار انجام نمی‌شود.
6. **آزمون بوت بعدی برای OpenCode S4U:** پس از روشن شدن سیستم، تا زمان بررسی لاگین تعاملی انجام نشود یا مستقیماً بررسی شود که آیا Task سرویس را پیش از لاگین بالا می‌آورد (شاهد فعلی: سرویس از Session تعاملی آغاز شده است).
7. **پس از تأیید Mac:** افزودن لیبل `linux-ci`، اجرای Smoke روی مک، سپس PR بازبینی‌شده برای حذف Pinهای `telar-msi` در Workflowهای Otragh.
8. **در صورت نیاز به Cold Boot دیگر:** تأیید صریح مالک پیش از هر Restart؛ هیچ Cold Boot بدون هماهنگی انجام نمی‌شود.

---

## پیوست: متن آمادهٔ ثبت در Notion

> عنوان پیشنهادی صفحه: **CI/CD & Self-Hosted Runners — وضعیت 2026-12-22**

```markdown
# CI/CD & Self-Hosted Runners — وضعیت MSI و Mac

## خلاصه
- میزبان MSI: DESKTOP-GNMT8VB — Windows 10 Enterprise 22H2 — WSL2 Ubuntu 26.04 — Docker 29.1.3
- چهار Runner repository-scoped روی یک میزبان: otragh، engineering-system، hossein-mahdavi-services، sania-elevator-platform
- لیبل استاندارد: linux-ci + مخصوص مخزن؛ MSI با msi/telar-msi؛ Mac در صورت افزودن باید linux-ci داشته باشد و msi نداشته باشد
- Cold Boot واقعی 2026-12-22 تأیید شد (WSL/Docker/Runner/Job پس از بوت)
- MySQL: هر سه Gate در Run 51021473944 پاس شد (Commit cf9f575)

## تصمیم‌ها (Decisions)
- مسیریابی استاندارد: runs-on: [self-hosted, linux-ci, <repo>]
- Pinهای telar-msi در Otragh تا تأیید Mac حفظ می‌شوند
- MySQL موقت روی tmpfs و Timeout 60 دقیقه (بدون تغییر تست‌ها)
- امنیت: فقط کد خصوصی قابل‌اعتماد؛ Docker Group = Root در VM؛ بدون Secret در مستندات
- Taskهای S4U مخفی با بوت‌تریگر؛ Taskهای قدیمی حذف شدند

## وضعیت‌ها
| بخش | وضعیت |
| --- | --- |
| MSI CI Stack | تأییدشده |
| MySQL سه Gate | تأییدشده — Run 51021473944 |
| OpenCode Service/امنیت | تأییدشده (127.0.0.1:28894؛ /api/session بدون احراز هویت=401) |
| OpenCode Mobile | تست واقعی گوشی انجام نشده — نیازمند مالک |
| OpenCode S4U در Cold Boot | اثبات نشده — نیازمند بوت بعدی |
| Mac/UTM Runner | آفلاین؛ بدون دسترسی در این نشست |
| PRها | باز؛ منتظر بازبینی/ادغام مالک |

## کارهای باقی‌مانده (Tasks)
- [ ] اسکن QR و Pair گوشی (مالک)
- [ ] دسترسی Mac + راه‌اندازی launchd/pmset + افزودن linux-ci + Smoke
- [ ] Commit کردن Lockfile و بستن Issue #295
- [ ] بازبینی/ادغام PRهای #43، #44، #61، #6، #296
- [ ] آزمون بوت بعدی برای اثبات OpenCode S4U
- [ ] دسترسی Notion برای ثبت این صفحه

## لینک‌ها
- PR #43 engineering-system (گزارش نهایی و سند عملیاتی)
- PR #44 engineering-system، PR #61 hossein، PR #6 sania، PR #296 otragh
- Issue #295 (MySQL lockfile)، Issue #286 (Mac/UTM)
- Run 51021473944 (MySQL gates)
```

---

## یادداشت ممیزی مستقل و اصلاح مستندات — 2026-12-22

این یادداشت پس از بررسی مستقل گزارش و شواهد GitHub افزوده شد.

### راستی‌آزمایی مستقل GitHub

- Run [51021473944](https://github.com/telar-lab/otragh/actions/runs/51021473944) و Job `157522296083` مستقیماً از GitHub خوانده شدند؛ وضعیت Job برابر `completed / success` است.
- مراحل شماره ۱۰، ۱۱ و ۱۲ همان Job، به‌ترتیب Idempotency، Payment Reservation Concurrency و Admin Session Cookie Persistence، همگی `completed / success` هستند.
- بنابراین سه MySQL Gate و Job پس از Cold Boot از نظر شواهد GitHub تأیید مستقل شدند.
- Issue #295 همچنان OPEN است. موفقیت Gateها به‌معنای Commit یا Merge شدن Lockfile نیست؛ Lockfile تولیدشده باید در PR جداگانه بازبینی و ادغام شود.

### اصلاح ناسازگاری سند عملیاتی

در نسخهٔ قبلی runbook، جمله‌ای باقی مانده بود که می‌گفت اجرای Job واقعی پس از Cold Boot هنوز لازم است. این جمله با شواهد Run `51021473944` ناسازگار و منسوخ بود.

این جمله در فایل `docs/msi-wsl-ci-runner-operations-2026-12-21.md` اصلاح شد:
- Commit اصلاح runbook: `e7cf6ccae2652f4785ce079a78402abd635ce795`.
- معیار Cold Boot برای WSL/Docker/چهار Runner با Job واقعی پس از بوت تأیید شده است.
- شروع خودکار OpenCode توسط Task S4U همچنان تأییدنشده است و نباید با پذیرش CI یکسان تلقی شود.

### Notion

در 2026-12-22، شواهد MSI و MySQL به‌صورت Addendum تاریخ‌دار در صفحات موجود زیر ثبت شد:
- [DevOps & SRE Standard](https://app.notion.com/432b73a448ec81d7ab07f9bcf50a0add)
- [Engineering System Rollout & Acceptance Plan](https://app.notion.com/432b73a448ec81f59036f8329f4e978a)
- [Otragh — Execution Control & Continuity Log](https://app.notion.com/422b73a448ec81f2a8a6fbc8e5d9efd9)

تاریخچهٔ قدیمی حذف یا بازنویسی نشد؛ وضعیت جدید در Addendumهای تاریخ‌دار ثبت شد.

### مواردی که همچنان بسته نشده‌اند

- Lockfile remediation و Issue #295؛
- Mac/UTM و هم‌ارزی Runner مک؛
- Pair واقعی گوشی؛
- اثبات اجرای OpenCode توسط S4U در Cold Boot؛
- Review و Merge PRها؛
- هرگونه Production action.

این یادداشت هیچ‌گونه Merge، Approval، Deployment یا تغییر Production را مجاز یا اعلام نمی‌کند.

### وضعیت آخرین اعتبارسنجی PR #43 پس از این ممیزی

- Commit مربوط به یادداشت ممیزی مستقل: `8db7d40a451063cbb9ab8a088bc9ae4ec03fb5f0`.
- Run جدید Documentation Quality: [51025157359](https://github.com/telar-lab/engineering-system/actions/runs/51025157359) — FAILURE؛ Job `157534797785` با `steps=null` و بدون خروجی اجرایی قابل مشاهده.
- دریافت لاگ Job از GitHub با پاسخ 404 (`BlobNotFound`) ناموفق بود. بنابراین این نتیجه، شکست اعتبارسنجی محتوای Markdown را اثبات نمی‌کند؛ اما Check همچنان قرمز است و PR #43 همچنان Draft/open/unmerged می‌ماند.
- برای پذیرش PR، باید علت Runner/hosted-check یا مسیر اجرای Check روشن و یک اجرای exact-head قابل مشاهده و موفق ثبت شود. هیچ Gate یا Validator نباید حذف یا تضعیف شود.
