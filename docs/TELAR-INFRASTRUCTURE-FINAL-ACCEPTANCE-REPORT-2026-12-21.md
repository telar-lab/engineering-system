# گزارش نهایی پذیرش زیرساخت Telar Otagh Lab — 2026-12-21

> به‌روزرسانی نهایی: 2026-12-23 (وقت محلی MSI، UTC+03:30؛ آدندوم بخش N). این گزارش برای ممیزی مستقل ChatGPT تهیه شده و جایگزین هیچ‌کدام از گزارش‌های تاریخی نمی‌شود؛ تاریخچه در `docs/workstation-readiness-and-private-ci-2026-12-19.md` حفظ شده است. هیچ توکن، رمز، لینک Pairing، QR، کلید SSH یا آدرس محرمانه‌ای در این سند وجود ندارد.

| مورد | مقدار |
| --- | --- |
| میزبان MSI | `DESKTOP-GNMT8VB` — Windows 10 Enterprise 22H2 build `19045.6456` — MSI CX61 2PC — Core i7-4710MQ — 7.92 GB RAM — HDD مکانیکی |
| شاخهٔ مستندات | `telar-lab/engineering-system` — PR #43 (Draft) — `docs/msi-workstation-readiness-2026-12-19` |
| سند عملیاتی | `docs/msi-wsl-ci-runner-operations-2026-12-21.md` |
| Runbook مک/UTM | [mac-utm-self-hosted-runner-runbook-2026-12-23.md](mac-utm-self-hosted-runner-runbook-2026-12-23.md) — فقط مستند/برنامهٔ دستی؛ مک در این مأموریت متصل، نصب یا تغییر داده نشد |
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

---

## ممیزی جامع، سخت‌سازی و پذیرش نهایی — فاز دوم (2026-12-22 بعدازظهر، UTC+03:30)

این بخش نتیجهٔ ممیزی مستقل مجدد در بازهٔ 13:29–13:40 محلی 2026-12-22 است و وضعیت‌های قدیمی‌تر را در موارد مشخص‌شده اصلاح می‌کند. در این فاز هیچ Workflow، تست، کد یا Merge تغییر نکرد؛ هیچ Docker prune، Pairing جدید یا Reboot انجام نشد. تنها تغییر پیکربندی میزبان، غیرفعال‌سازی سرویس بی‌استفادهٔ `landscape-client` بود.

### ۱. بازبینی واقعی Windows و WSL

| مورد | مقدار مشاهده‌شده در 2026-12-22 |
| --- | --- |
| Windows | Windows 10 Enterprise 22H2، build `19045.6456`، `LastBootUpTime=2026-12-22 12:21:44` |
| سخت‌افزار | MSI CX61 2PC، Core i7-4710MQ (4 هسته/8 رشته، 2.50 GHz)، RAM کل 7.92 GB (آزاد 0.89–1.44 GB) |
| دیسک | TOSHIBA MQ01ABD100، HDD 932 GB، Healthy/OK؛ `C:` از 131.2 GB حدود 23.4 GB آزاد |
| Power | High performance؛ `STANDBYIDLE=0` و `HIBERNATEIDLE=0` روی AC/DC؛ باتری 0% (میزبان mains-only) |
| مجازی‌سازی | `HypervisorPresent=True`؛ `Microsoft-Windows-Subsystem-Linux=Enabled`، `VirtualMachinePlatform=Enabled`، `Microsoft-Hyper-V-All=Disabled` |
| فایروال | هر سه Profile (Domain/Private/Public) فعال؛ Inbound پیش‌فرض `NotConfigured` |
| WSL | WSL `3.0.5.0`، Kernel `6.18.58.1-microsoft-standard-WSL2`، Distribution پیش‌فرض `Ubuntu` نسخهٔ 2 |
| Ubuntu | Ubuntu 26.04.1 LTS؛ systemd پس از رفع `landscape-client` در وضعیت `running` |
| Isolation | `/etc/wsl.conf` بدون تغییر؛ `findmnt -t 9p,drvfs` فقط `drivers` روی `/usr/lib/wsl/drivers` با `ro` |
| منابع WSL | 6 vCPU، RAM کل 3.8 GiB (مصرف ~830 MiB، available ~3.0 GiB)، Swap 2.0 GiB، Load ~1.06 |
| دیسک WSL | `/dev/sdd` 1007 GB با ~11 GB مصرفی؛ `ext4.vhdx` برابر 9.63 GB |
| شبکه/DNS | DNS نام `github.com` را resolve می‌کند؛ `https://github.com` و `https://api.github.com` = HTTP 200؛ `public.ecr.aws/v2/` و `ghcr.io/v2/` = HTTP 401 (احراز هویت مورد انتظار Registry) |
| زمان | `System clock synchronized: yes`، NTP active |
| رویدادهای بوت | System event `1074` خاموشی `2026-12-21 15:38:14`؛ Kernel-General `12` شروع سیستم `2026-12-22 12:21:45`؛ EventLog `6005` در `12:22:20` |

- رویدادهای خطای غیرمرتبط ویندوز در 36 ساعت اخیر: خطای Windows Update (`0x80073D02`)، هشدار TPM دربارهٔ Secure Boot CA/keys، Timeout سرویس Intel Rapid Storage Technology و Timeout سرویس Windows Presentation Foundation Font Cache. این موارد به CI/WSL مربوط نیستند و تغییری روی آن‌ها انجام نشد.
- بسته‌های قابل ارتقای Ubuntu: 55 بسته، از آن‌ها 0 بستهٔ Security. ارتقا انجام نشد (نیازمند تأیید مالک و زمان‌بندی؛ ریسک HDD/قطعی سرویس).
- `landscape-client.service` در بوت با `condition operation timed out` شکست می‌خورد و systemd را `degraded` می‌کرد. با `systemctl disable --now landscape-client.service` غیرفعال شد؛ اکنون `is-system-running=running` است. Rollback: `systemctl enable --now landscape-client.service`.

### ۲. تست‌های واقعی Docker و بازیابی

همهٔ منابع آزمایشی با پیشوند `msi-audit-20261222-` ساخته و پس از تست پاک شدند؛ در پایان 0 Container آزمایشی باقی ماند.

| آزمون | نتیجه | شاهد |
| --- | --- | --- |
| Docker CLI ↔ Daemon | PASS | Engine `29.1.3`، Driver `overlayfs`، Cgroup `systemd`، API متصل |
| Containerd | PASS | `active`/`enabled`؛ `docker.service` با `Restart=always` |
| دریافت Image از ECR | PASS | `public.ecr.aws/docker/library/alpine:3.20`؛ 21 ثانیه |
| اجرای Container با Healthcheck/tmpfs/Logs | PASS | `status=running health=healthy`، logs=`booted`، tmpfs=`rw` |
| توقف/حذف/اجرای مجدد | PASS | توقف با Exit 137، `rm_rc=0`، اجرای مجدد Container پس از Restart Docker موفق |
| Policy/Network/Volume آزمایشی | PASS | restart test اجرا شد؛ DNS alias (`172.18.0.2`) و HTTP بین Containerها برقرار؛ نوشتن/خواندن Volume با دو Container و حذف موفق |
| Docker Compose | PASS | `compose config -q` = 0؛ `up -d` = healthy؛ logs=`compose-ok`؛ `down` شبکه را حذف کرد |
| بازیابی Docker | PASS | `systemctl restart docker` در 3 ثانیه؛ docker/containerd فعال؛ هر چهار Runner فعال؛ 4 Listener؛ لاگ خطای Journal = 0 |
| دسترسی کاربر Runner | PASS | `telar-runner` عضو `docker` است و `docker ps` کار می‌کند؛ `sudo -n true` رد می‌شود (بدون sudo) |

### ۳. Docker storage و سیاست پاک‌سازی

| منبع | وضعیت |
| --- | --- |
| Images | 3 Image، 2.35 GB؛ یک Image dangling قدیمی MySQL (`2eefa3710282`، 1.1 GB) |
| Containers | فقط `msi-mysql-diagnostic` با وضعیت Exited (255)؛ کانتینر فعال = 0 |
| Volumes | 14 Volume، 2.97 GB (2.75 GB قابل بازپس‌گیری، 1 فعال) |
| Build Cache | 0 |
| Journal / Logs | systemd journal = 152.1 MB؛ `_diag` رانرها 0.38–4.2 MB هرکدام (~6.1 MB کل) |

هیچ پاک‌سازی‌ای اجرا نشد. `docker system prune -a --volumes` بدون تأیید صریح مالک ممنوع است. سیاست امن: ابتدا `docker ps -a`، `docker image ls -f dangling=true`، `docker volume ls` و `docker system df`؛ سپس حذف فقط منابع نام‌دار و بی‌خطر؛ حذف Volume فقط با تأیید مالک. آستانهٔ هشدار پیشنهادی: آزاد `C:` کمتر از 15 GB هشدار و کمتر از 8 GB بحرانی؛ مصرف ریشهٔ WSL بیش از 90% هشدار؛ Journal بیش از 500 MB → `journalctl --vacuum-size=300M`؛ `_diag` بیش از 1 GB → بررسی.

### ۴. بازبینی MySQL (بدون اجرای مجدد تست‌های سنگین)

- شاخهٔ `security/remediate-composer-advisories` در GitHub هنوز روی `cf9f575646c58e37804aef85919e2ff812e142cd` است و Workflow در همان SHA بازبینی شد: `runs-on: [self-hosted, Linux, X64, otragh, telar-msi]`، `timeout-minutes: 60`، `concurrency: composer-security-remediation` با `cancel-in-progress: true`، سرویس `public.ecr.aws/docker/library/mysql:8.4` با `--tmpfs /var/lib/mysql:rw,size=1500m` و `--health-start-period=5m`، هر سه Gate و `--exclude-group=mysql` بدون تغییر.
- چون کد و Workflow از ران موفق `51021473944` تغییر نکرده‌اند، طبق اصل «پرهیز از اجرای غیرضروری تست‌های سنگین» آن شواهد معتبر می‌مانند: 397 تست غیرMySQL (2386 Assertion)، Gate 1: 4 تست/22 Assertion، Gate 2: 1 تست/9 Assertion، Gate 3: 2 تست/14 Assertion.
- بازبینی مستقل Container موقت: `msi-audit-20261222-mysql` از همان Image ECR (`8.4.13`)، با `--tmpfs /var/lib/mysql:rw,size=1500m`، `--memory=1g`، `--cpus=2` و Healthcheck؛ پس از 30 ثانیه `healthy` شد. دیتابیس‌های مشاهده‌شده: `otragh_test` و دیتابیس‌های سیستمی؛ هیچ دادهٔ Production در دسترس نبود.
- اجرای `php artisan migrate:fresh --force` در Workspace Otragh با کاربر `telar-runner` و env تست (`DB_DATABASE=otragh_test`) در 15 ثانیه موفق شد. Container حذف شد (`removed_rc=0`) و اکنون هیچ Listener روی Port 3306 وجود ندارد.

### ۵. بازبینی چهار Runner و Workflowها

- هر چهار Runner آنلاین و Idle هستند؛ نسخهٔ Runner `2.339.1`؛ هر چهار سرویس `active/running` و `enabled` (MainPID `881–884`، Listener PIDهای `920–923`، uptime ~1h11m)؛ User=`telar-runner`؛ WorkingDirectory اختصاصی `/home/telar-runner/actions-runners/<repo>`؛ `.credentials` با mode `600`؛ `.env` هر رانر فقط `LANG=C.UTF-8` (بدون Secret)؛ `.path`ها فقط Linux PATH.
- Drop-in واقعی هر چهار Unit فایل `override.conf` است (شامل `After=docker.service`، `Wants=docker.service`، `Restart=always`، `RestartSec=10`).
- شواهد Job واقعی هر مخزن مجدداً از GitHub تأیید شد: `50778109653` (engineering-system، `msi-wsl-engineering-system`)، `50778117306` و `50778828916` (hossein، `msi-wsl-hossein-mahdavi-services`)، `50778375169`/`50778930361`/`50778930801` (sania، `msi-wsl-sania-elevator-platform`)، `50779829521` و `51021473944` (otragh، `msi-wsl-otragh`) — همگی SUCCESS.
- بررسی Workflowها:

| مخزن | شاخهٔ پیش‌فرض (main) | شاخهٔ PR / تغییر مسیر |
| --- | --- | --- |
| engineering-system | `docs-quality.yml`: `runs-on: ubuntu-latest`، timeout 5، concurrency بر اساس ref با cancel، permissions `contents: read` | PR #44: `runs-on: [self-hosted, linux-ci, engineering-system]` |
| hossein-mahdavi-services | `docs-quality.yml`: `runs-on: ubuntu-24.04`، timeout 5، concurrency بر اساس workflow+ref | PR #61: `runs-on: [self-hosted, linux-ci, hossein-mahdavi-services]` |
| sania-elevator-platform | Workflow ندارد | PR #6: افزودن `runner-smoke.yml` با `runs-on: [self-hosted, linux-ci, sania-elevator-platform]`، permissions `contents: read`، بدون Secret، timeout 5 |
| otragh | Workflowهای main روی `ubuntu-latest` (از جمله `backend-quality.yml`، `backend-cpanel.yml`، `frontend-cpanel.yml`) | PR #296: Smoke روی `[self-hosted, Linux, X64, otragh, linux-ci]`؛ شاخهٔ امنیتی: `[self-hosted, Linux, X64, otragh, telar-msi]`، timeout 60، concurrency اختصاصی |

- سیاست «در هر لحظه فقط یک Job سنگین» در Workflowها به‌صورت فنی اعمال نشده است؛ Concurrency Groupهای GitHub در محدودهٔ هر مخزن‌اند و قفل Cross-Repo ندارند. این سیاست باید عملیاتی/زمان‌بندی‌شده رعایت شود (یا با هماهنگی مالک، مکانیزم صف خارجی اضافه شود). Workflowهای Smoke هیچ Secret ندارند و permissions آن‌ها فقط خواندن است.

### ۶. علت اثبات‌شدهٔ شکست Checkهای PR #43 (اصلاح گزارش قبلی)

- Runهای `51025157359` (head `8db7d40a`) و `51025256468` (head `e4947e52`) هر دو در Job `Validate documentation` شکست خوردند؛ Job در 6–7 ثانیه با 0 Step و بدون Runner به پایان رسید و Log با 404 `BlobNotFound` در دسترس نیست.
- Annotation رسمی Check-run روی هر دو Commit دقیقاً می‌گوید: «The job was not started because recent account payments have failed or your spending limit needs to be increased. Please check the 'Billing & plans' section in your settings».
- بنابراین علت اثبات‌شده **محدودیت Billing/Spending Limit حساب GitHub برای Runnerهای Hosted** است؛ نه تخصیص Runner، نه خطای شروع Job سلف‌هاستد، نه خطای YAML (Job هرگز شروع نشده)، نه ذخیره‌سازی Log و نه شکست محتوای Markdown/Validator. اعتبارسنجی محلی در WSL (86 فایل Markdown) قبلاً موفق بوده است.
- شاخهٔ PR #43 هنوز Workflow قدیمی `runs-on: ubuntu-latest` را دارد. PR #44 همان Workflow را به `[self-hosted, linux-ci, engineering-system]` منتقل می‌کند. راه‌حل: رفع Billing توسط مالک یا ادغام/به‌روزرسانی PR #43 روی مسیر Self-Hosted. هیچ Validator/Gate حذف یا تضعیف نشد و نباید Commit خالی برای اجرای مجدد ایجاد شود.

### ۷. امنیت، Secretها، شبکه و OpenCode

- کاربران: `ciadmin` (uid 1000) عضو `sudo`، `adm`، `cdrom`، `dip`، `plugdev`، `users` و کاربر پیش‌فرض WSL است؛ `telar-runner` (uid 1001) فقط عضو `telar-runner` و `docker` است و `sudo` ندارد. Homeها mode `750`؛ دایرکتوری والد رانرها متعلق به root با mode `755` و هر دایرکتوری رانر متعلق به `telar-runner` با `755`؛ `.credentials` هر رانر mode `600`؛ `.env`ها فقط `LANG=C.UTF-8`؛ History کاربر رانر وجود ندارد و برای root نیز History ثبت نشده است.
- Socket داکر `srw-rw---- root:docker` است؛ عضویت در گروه `docker` عملاً برابر Root داخل VM است. این ریسک ثبت شد؛ طبق دستور کار، دسترسی فعلی بدون جایگزین آزمایش‌شده حذف نشد.
- Secret scan (بدون چاپ مقدار): الگوهای `ghp_`، `github_pat_`، `gho_`، `BEGIN ... PRIVATE KEY`، لینک `opentunnel.xyz` و `password=...` در فایل‌های مستندات مخزن engineering-system = 0 مورد؛ History پاورشل (745 خط) = 0 مورد؛ History بش `ciadmin` (556 خط) فقط 4 خط با الگوی `PASSWORD=` (مربوط به متغیرهای تست/MySQL؛ هیچ GitHub Token یا Private Key یافت نشد). متغیر محیطی `GOOGLE_API_KEY` در ویندوز وجود دارد (مقدار خوانده/ثبت نشد). در Backup ساخته‌شده نیز 0 مورد Secret یافت شد.
- شبکه: فایروال ویندوز در هر سه Profile فعال است. OpenCode فقط روی `127.0.0.1:28894` Listen می‌کند؛ Portهای `22`، `3306`، `3389` و `5985` باز نیستند؛ سرویس‌های Listen غیرCI موجود: `445/139/135` (System/svchost)، `7516` (3ds Max 2012 license/server)، `5040` و چند سرویس ویندوزی. در WSL فقط `systemd-resolved` روی `127.0.0.53/54` و `containerd` روی `127.0.0.1:36811` Listen می‌کنند. هیچ سرویس CI روی اینترفیس عمومی Listen نمی‌کند.
- OpenCode: نسخهٔ CLI `v2.6.6`، PID `5724`، Session 1، شروع `12:32:55`، دستور `serve --service`؛ `GET http://127.0.0.1:28894/` = 200 و `GET /api/session` بدون احراز هویت = 401. کلیدهای `service.json` فقط `password` و اطلاعات Remote هستند (مقادیر ثبت نشد).
- اتصال موبایل: مالک در مأموریت جاری تأیید کرده که Pairing و اتصال موبایل کار می‌کند؛ در این فاز هیچ لینک/QR جدید ساخته نشد و نشست فعال مختل نشد. این مورد اکنون **تأییدشده توسط مالک (PASS با تأیید مالک)** است؛ تست فنی مستقل جدید عمداً انجام نشد.
- راه‌اندازی خودکار OpenCode توسط Task S4U همچنان **NOT VERIFIED** است: Task `Telar-OpenCode-Service-Autostart` در `12:22:52` اجرا شده و `LastTaskResult=0` دارد، اما در Log نه‌Entry‌ای «starting» از آن زمان نیست و در `12:42:50` ثبت شده `service already listening on 28894; exiting`؛ Listener فعلی از Session تعاملی 1 و مسیر `AppData\Roaming\rune-opencode.stable\...` در `12:32:55` شروع شده، در حالی که Wrapper مسیر `AppData\Local\Programs\ai.opencode.desktop\opencode-cli.exe` را ترجیح می‌دهد. اثبات نهایی نیازمند Boot بعدی با تأیید مالک و بدون اجرای دستی/تعاملی برنامه است.
- Notion: در این نشست هیچ ابزار/Token/دسترسی Notion موجود نیست؛ بنابراین نه به‌روزرسانی انجام شد و نه می‌توانم ادعای ثبت Addendum در یادداشت `8db7d40a` را مستقلاً تأیید کنم. متن آمادهٔ ثبت همچنان در پیوست همین گزارش موجود است. (صفحه‌های ذکرشده در آن یادداشت: DevOps & SRE Standard، Engineering System Rollout & Acceptance Plan، Otragh Execution Control & Continuity Log.)

### ۸. Toolchain و نیاز مخازن

| ابزار | نسخه/وضعیت | نیاز فعلی CI |
| --- | --- | --- |
| git | `2.53.0` | همهٔ مخازن |
| gh | `2.108.0` | مدیریت GitHub |
| PHP | `8.5.4` | Otragh |
| Composer | موجود (در حالت غیرتعاملی Pluginها غیرفعال) | Otragh |
| Python | `3.14.4` | Validator مستندات engineering-system و hossein |
| Docker / Compose | `29.1.3` / `2.40.3` | Otragh (MySQL) و Smoke |
| jq / make / gcc / openssl / curl | `1.8.1` / `4.4.1` / `15.2.0` / `3.5.5` / `8.18.0` | ابزارهای عمومی Build/بررسی |
| Node.js / npm / pnpm / yarn | نصب نیست | در Workflowهای فعلی استفاده نمی‌شود؛ برای پروژه‌های JS آینده لازم خواهد شد |
| pip3 / MySQL Client | نصب نیست | CI فعلی Python فقط `python3` نیاز دارد؛ MySQL از طریق Container تست می‌شود |

نتیجه: Toolchain فعلی برای CI چهار مخزن کافی است؛ افزودن Node/Python Package Manager و MySQL Client برای پروژه‌های آینده توصیه می‌شود ولی بدون نیاز واقعی نصب نشد.

### ۹. Backup، Logs و Recovery

- Backup پیکربندی غیرمحرمانه ساخته شد: `C:\Users\Ideal\Backups\telar-msi-infra\2026-12-22\` شامل `wslconfig.txt`، `wsl-configs.tar.gz` (شامل `/etc/wsl.conf`، `/etc/fstab`، 4 Unit، 4 `override.conf` و 4 `.path`؛ لیست tar تأیید شد)، XML دو Scheduled Task، `start-opencode-service.ps1` و `README.txt`. این Backup شامل `.credentials`، `service.json`، Pairing، `gh` auth یا VHDX کامل نیست و Restore آن روی میزبان فعال آزمایش نشد؛ روش Restore در README و Runbook آمده است. پوشهٔ `OpenCode-Backups` دارای پوشه‌های `2026-12-20` و `2026-12-21` است که عمدتاً فایل‌های تشخیصی/پیکربندی OpenCode هستند، نه Backup کامل زیرساخت.
- لاگ‌ها: journal با دسترسی root؛ لاگ هر Runner از `journalctl -u <unit>` و `_diag` (حداکثر 4.2 MB)؛ لاگ Docker با `docker logs`؛ نتیجهٔ Taskها با `Get-ScheduledTaskInfo`؛ لاگ Wrapper در `C:\Users\Ideal\.local\state\opencode\autostart-service.log`. ابزار Monitoring سنگین نصب نشد.
- Runbook در `docs/msi-wsl-ci-runner-operations-2026-12-21.md` بخش 11 به‌روزرسانی شد و شامل رفع `landscape-client`، سیاست پاک‌سازی Docker، Backup، بررسی Billing و وضعیت OpenCode است؛ بخش 8 نیز Failure Modeها و Recovery را پوشش می‌دهد. برای خرابی WSL/Docker/Runner/Registration/OpenCode/Workspace/GitHub/Startup: ابتدا `Get-ScheduledTaskInfo` و `wsl -l -v`؛ سپس `systemctl status/is-active docker containerd`؛ سپس `systemctl restart docker` و ری‌استارت Unitهای Runner در صورت نبود Job فعال؛ در صورت از دست رفتن Registration، نصب مجدد Runner با Token جدید فقط توسط مالک (Token در گزارش ثبت نمی‌شود)؛ برای فضای Docker، حذف منابع نام‌دار با تأیید مالک؛ برای Workspace خراب، پاک‌سازی فقط پوشهٔ `_work` همان مخزن پس از Idle بودن Runner.

### ۱۰. جمع‌بندی فاز دوم و تصمیم نهایی

| معیار | وضعیت | شاهد |
| --- | --- | --- |
| Windows/WSL/Isolation | PASS | بازبینی 13:29–13:40؛ `findmnt`، `/etc/wsl.conf`، `systemctl running` پس از رفع landscape |
| Docker Engine/Compose/Health/Network/Volume/tmpfs | PASS | جدول تست‌های فاز دوم |
| Recovery کنترل‌شده Docker | PASS | Restart 3 ثانیه‌ای، 4 Runner فعال، Container پس از Restart موفق، بدون Journal Error |
| MySQL Container/tmpfs/Health/Migration/پاک‌سازی | PASS | Container healthy در 30s، `migrate:fresh` در 15s، حذف کامل؛ شواهد سه Gate ران `51021473944` معتبر |
| چهار Runner independent + Job واقعی | PASS | 4 Runner آنلاین/Idle، Jobهای واقعی هر مخزن + Job پس از Cold Boot |
| Cold Boot CI stack | PASS | شواهد بوت 2026-12-22 و Run `51021473944`؛ رویدادهای 1074/12/6005 |
| Cold Boot OpenCode S4U | NOT VERIFIED | Listener از Session تعاملی؛ لاگ Task بدون خط starting |
| اتصال موبایل OpenCode | PASS (تأیید مالک) | تأیید مالک در مأموریت جاری؛ بدون ساخت QR جدید |
| Secret/Network/Security | PASS با ریسک مستند | Secret scan 0 مورد بحرانی، فایروال فعال، Bind فقط Loopback، Docker Group = Root در VM ثبت شد |
| Backend/WSL Backup | PARTIAL | Backup پیکربندی غیرمحرمانه ساخته شد؛ VHDX/Registration/OpenCode auth و Restore Drill نداریم |
| Toolchain | PASS برای CI فعلی | PHP/Composer/Python/Docker/Git موجود؛ Node و pip3/mysql client نیستند (نیاز فعلی ندارند) |
| GitHub PR #43 Check | FAIL (خارج از کنترل MSI) | Annotation Billing/Spending Limit؛ مسیر رفع: Billing مالک یا PR #44 |
| Notion | BLOCKED در این نشست | ابزار/Token موجود نیست؛ ادعای ثبت قبلی مستقلاً قابل تأیید نیست |
| PRها/Merge/Issue #295 | OPEN (مالک) | هیچ PR Merge نشد؛ Issue #295 و #286 باز؛ Lockfile Commit نشد |

**تصمیم نهایی: ACCEPTED WITH DOCUMENTED LIMITATIONS** — زیرساخت CI/WSL/Docker/Runner/MySQL/Isolation/Cold Boot و تست‌های واقعی Docker/Compose/Recovery کامل و پایدار است و نقص بحرانی حل‌نشده‌ای در CI MSI وجود ندارد. محدودیت‌های مستند: اثبات‌نشده‌بودن S4U برای OpenCode، محدودیت Billing حساب GitHub برای Runnerهای Hosted (Checkهای PR #43)، ریسک Docker Group/Root، نبود Backup کامل VHDX و Restore Drill، نبود ابزارهای Node/pip3/MySQL Client برای پروژه‌های آینده، باقی‌ماندهٔ منابع قابل پاک‌سازی Docker (نیازمند تأیید مالک) و 55 بستهٔ غیرامنیتی Ubuntu؛ همچنین Mac/UTM خارج از این مأموریت است و PRها/Issue #295 نیازمند بازبینی و تأیید مالک‌اند.

### ۱۱. تغییرات این فاز و Rollback

| تغییر | دلیل | تست | Rollback |
| --- | --- | --- | --- |
| `systemctl disable --now landscape-client.service` | رفع `degraded` شدن systemd و Timeout بی‌استفاده در بوت | `systemctl is-system-running` = `running`؛ سرویس inactive/disabled | `systemctl enable --now landscape-client.service` |
| ساخت `C:\Users\Ideal\Backups\telar-msi-infra\2026-12-22\` | Backup پیکربندی غیرمحرمانه | لیست tar و اسکن Secret = 0 | حذف پوشه |
| به‌روزرسانی Runbook (بخش‌های 1، 3، 6 و 11) و همین Addendum | ثبت شواهد فاز دوم، رفع ابهام Drop-in، Backup، Billing و وضعیت موبایل | `python3 scripts/validate_docs.py` در WSL | برگشت Commit مستندات |

هیچ تغییر دیگری روی Workflow، کد، تست، Docker Volume/Image، OpenCode/Pairing، Task Scheduler یا سیستم‌عامل انجام نشد.

---

# گزارش نهایی آمادگی و تحویل — مأموریت 2026-12-22 (فاز سوم؛ به‌روزرسانی شواهد بوت سرد 2026-12-23)

این بخش گزارش نهایی مأموریت «آمادگی نهایی Telar Otagh Lab» است. یافته‌های جدید این فاز، برخی ادعاهای فاز دوم را اصلاح می‌کند؛ به‌ویژه نتیجهٔ تازهٔ Task راه‌اندازی WSL و ارتقای بسته‌های امنیتی Ubuntu. هیچ Merge، Approval، Deployment، Docker Prune/Volume Delete، Secret Rotation یا Pairing جدیدی انجام نشد؛ Reboot نیز توسط این مأموریت انجام نشد و شواهد بوت سرد 2026-12-23 از Boot واقعی میزبان (10:51:35) گرفته شده است.

## A. خلاصه اجرایی (Executive Summary)

- **وضعیت عملیاتی فعلی:** MSI با WSL/Ubuntu 26.04.1، systemd در وضعیت `running` (بدون Unit شکست‌خورده)، Docker/Compose فعال، چهار Runner مستقل آنلاین/Idle و MySQL با tmpfs عملیاتی است. Run واقعی `51021473944` هر سه MySQL Gate را روی Runner `msi-wsl-otragh` با موفقیت گذرانده است.
- **سخت‌سازی انجام‌شده:** چهار خط حاوی `MYSQL_ROOT_PASSWORD=` از History کاربر `ciadmin` حذف شد (556→552، اکنون 0)؛ Node.js `24.24.0` LTS با تأیید SHA-256 نصب و برای `telar-runner` تأیید شد؛ 73 بستهٔ Ubuntu (از جمله به‌روزرسانی‌های امنیتی PHP/Kerberos/systemd) ارتقا یافت و 6 بستهٔ Mesa باقی ماند؛ Backup کامل WSL با Script قابل تکرار، SHA-256 و ACL محدود ساخته شد و بازیابی غیرمخرب بخش‌های کلیدی تأیید شد؛ سیاست Cross-Repo Concurrency و قفل `flock` مستند/آزمایش شد.
- **اعتبارسنجی پروژه‌ها:** Otragh در Snapshot شاخهٔ امنیتی `cf9f575` با Node 24.24.0: `npm ci`، `tsc`، 181 تست (0 خطا) و Vite build همگی PASS؛ Dama PR #45 در Snapshot `863a42e7`: `npm ci`، 25 تست، ESLint، TypeScript و Next.js build (11 Route) همگی PASS و `npm audit` صفر آسیب‌پذیری. این شواهد محلی، جایگزین CI دقیقِ Head یا مجوز Merge/Deploy نیست.
- **مستندات و Engineering System:** پروفایل‌های Otragh/Dama/Sania و README به‌روزرسانی شد؛ شاخه‌های PR #42 و PR #41 با رفع Newlineهای ناقص در WSL اعتبارسنجی شدند (PR #42: 115 فایل Markdown و 38 Skill ساختاری؛ PR #41: 85 فایل Markdown) اما Checkهای Hosted آن‌ها همچنان به‌علت Billing مسدود است. تغییرات مستندات/Backup Script در شاخهٔ PR #43 ثبت شد (Commit والد `740a47ed0f`؛ SHA نهایی در کامنت PR #43/گزارش تحویل اعلام شده است). اعتبارسنجی محلی: Validated 86 Markdown files: local links and whitespace checks passed..
- **محدودیت‌های کلیدی:** بوت سرد WSL در آزمون واقعی 2026-12-23 (Boot ویندوز 10:51:35) با Task S4U تأیید شد: Task در 10:52:22 اجرا شد، WSL در 10:55:55 بالا آمد، Keepalive `/bin/sleep infinity` در 10:56:11 و چهار Runner تا 10:56:53 متصل شدند؛ مقدار `LastTaskResult=267009` یعنی Task هنوز Running است، نه خطا. با این حال S4U مربوط به OpenCode هنوز اثبات نشده است (Listener فعلی از Session تعاملی/مسیر Roaming آغاز شده و Log Task فقط «service already listening» دارد). Checkهای Hosted به‌علت Billing حساب GitHub شکست می‌خورند. Issue #295 (Lockfile remediation) باز است و Production/Release معلق/ممنوع است. Notion در دسترس نیست.
- **تصمیم نهایی:** `READY WITH DOCUMENTED LIMITATIONS` — سیستم اکنون قابل استفاده است و بوت سرد WSL/CI تأیید شده، اما برای «بوت خودکار OpenCode بدون دخالت» و «انتشار Production» آماده اعلام نمی‌شود؛ جزئیات در بخش L.

## B. پذیرش زیرساخت (Infrastructure Acceptance)

| مورد | شاهد 2026-12-22 | وضعیت |
| --- | --- | --- |
| میزبان | Windows 10 Enterprise 22H2 build `19045.6456`، Core i7-4710MQ 4C/8T، RAM کل 7.92 GB، HDD 932 GB سالم؛ `C:` حدود 25.3 GB آزاد | PASS |
| WSL | WSL `3.0.5.0`، Kernel `6.18.58.1`، Ubuntu `26.04.1` LTS؛ `systemd` = `running`، `failed=0`؛ Isolation با `automount=false`/`interop=false` و فقط `drivers` روی 9p | PASS |
| منابع | 6 vCPU، 3.8 GiB RAM (حدود 2.96 GB آزاد پس از ارتقا)، Swap 2 GiB؛ WSL root 11 GB مصرفی از 1007 GB | PASS |
| Docker | Engine `29.1.3`، Compose `2.40.3`، `docker`/`containerd` active؛ تست‌های ECR/Healthcheck/tmpfs/Network/Volume/Compose/Recovery در فاز دوم PASS؛ Containerهای موقت تست پاک شدند؛ Container تشخیصی متوقف و Volumeهای موقت باقی‌مانده برای حذف نیازمند تأیید مالک هستند | PASS |
| MySQL Gate | Run `51021473944`، Job `157522296083`، Head `cf9f575646c5`، SUCCESS؛ 397 تست غیرMySQL + سه Gate (4/22، 1/9، 2/14)؛ tmpfs `/var/lib/mysql:rw,size=1500m` و Timeout 60 دقیقه | PASS |
| Runnerها | هر چهار Runner نسخهٔ `2.339.1`، آنلاین/Idle؛ سرویس‌ها `active/enabled`؛ کاربر `telar-runner` بدون sudo و عضو `docker`؛ هر چهار Unit پس از ارتقای Ubuntu فعال | PASS |
| برچسب‌ها | `msi-wsl-engineering-system` = `self-hosted,Linux,X64,linux-ci,msi,engineering-system`؛ `msi-wsl-otragh` افزون بر آن `otragh,telar-msi`؛ Hossein و Sania هرکدام Label مخزن خود؛ Runner مک `telar-private-ci-otragh` آفلاین (خارج از دامنه) | PASS با محدودیت Mac |
| به‌روزرسانی Ubuntu | `apt-get upgrade` با `rc=0`؛ 79→6 بستهٔ قابل ارتقا؛ PHP `8.5.4-0ubuntu1.9`، Kerberos `4.4`، systemd `259.9` و سایر بسته‌ها؛ بدون Kernel/WSL/Docker upgrade؛ بدون Reboot | PASS با یادداشت Reboot |
| OpenCode | `v2.6.6`، PID `5724`، فقط `127.0.0.1:28894`؛ `GET /` = 200، `/api/session` بدون احراز هویت = 401؛ اتصال موبایل به تأیید مالک PASS؛ بدون Pairing/QR جدید | PASS (اپراتوری) |
| بوت خودکار WSL S4U | بوت سرد 2026-12-23: Task `Telar-WSL-Ubuntu-Developer-Autostart` در 10:52:22 با Boot Trigger اجرا شد؛ `State=Running` و `LastTaskResult=267009` (یعنی Task هنوز در حال اجراست، نه خطا)؛ `wsl.exe` pid `6564` در 10:52:38، `/sbin/init` در 10:55:55، Keepalive `/bin/sleep infinity` (pid `315`) در 10:56:11 و اتصال چهار Runner در 10:56:49–10:56:53، همه بدون اجرای دستی | **PASS (آزمون بوت 2026-12-23)** |
| بوت خودکار OpenCode S4U | Task `Telar-OpenCode-Service-Autostart`: State=`Ready`، LastRun=`2026-12-23 10:52:22`، Result=`0`؛ اما Log (`C:\Users\Ideal\.local\state\opencode\autostart-service.log`) فاقد Entry «starting» از این بوت است و فقط در 11:17:21 «service already listening on 28894; exiting» ثبت کرده؛ Listener فعلی pid `9628` از 11:02:31 و مسیر Roaming شروع شده و Desktop در 10:59:53 ایجاد شده است | **NOT VERIFIED** |

- **اصلاح مهم (2026-12-23):** یافتهٔ 2026-12-22 دربارهٔ `LastTaskResult=1` Task راه‌اندازی WSL با آزمون بوت سرد تازه در 2026-12-23 اصلاح می‌شود: Task موردنظر در بوت واقعی اجرا شد و WSL، Keepalive و هر چهار Runner را به‌صورت خودکار و بدون اجرای دستی بالا آورد؛ مقدار `267009` (`0x41301`) در زمان بررسی یعنی Task همچنان Running است. نتیجه‌گیری «Cold Boot خودکار WSL» اکنون **PASS** است، اما «بوت خودکار OpenCode از طریق S4U» همچنان **NOT VERIFIED** است. WSL در زمان بررسی روشن و سرویس‌ها فعال بودند و همهٔ شواهد از بوت سرد 2026-12-23 گرفته شده است.
- **ارتقای Ubuntu:** بسته‌های قبلی «0 بستهٔ Security» در فاز دوم با `apt-get update` تازه اصلاح شد؛ 79 بسته شامل به‌روزرسانی‌های `resolute-security` برای PHP و Kerberos بودند. پس از ارتقا، سرویس‌ها، شبکه و هر چهار Runner سالم ماندند. 6 بستهٔ Mesa باقی‌مانده Forced نشدند. در جریان ارتقای 2026-12-22 Reboot انجام نشد؛ در بوت 2026-12-23 سرویس‌ها، Docker و هر چهار Runner پس از بوت سالم و آنلاین بودند.

## C. بازبینی امنیت (Security Review)

- **پاک‌سازی History:** دقیقاً چهار خط `MYSQL_ROOT_PASSWORD=` (خطوط قبلی 157، 220، 280، 468؛ دستورات تستی Docker) از `/home/ciadmin/.bash_history` حذف شد. تعداد خطوط 556→552؛ مالکیت `ciadmin:ciadmin` و Mode `600`. بررسی مجدد: `grep -c 'MYSQL_ROOT_PASSWORD='` = 0؛ الگوهای GitHub Token/Private Key = 0. خطوط باقی‌ماندهٔ حاوی کلمات کلیدی فقط ارجاع به متغیرهای Shell (`REG_TOKEN`/`RUNNER_REG_TOKEN`) دارند و هیچ مقدار واقعی ندارند. History برای root و `telar-runner` وجود ندارد.
- **اسکن Secret (فقط شمارش، بدون چاپ مقدار):** PowerShell History ویندوز 745 خط = 0؛ Sanitized Backup Bundle 6 فایل = 0؛ فایل‌های مستندات/اسکریپت مخزن = 0 Token/Private Key/Route واقعی؛ الگوی `opentunnel.xyz` فقط به‌صورت Placeholder مستند در سه فایل آمده است. متغیر ویندوزی `GOOGLE_API_KEY` وجود دارد ولی خوانده/ثبت نشد؛ هیچ Secret Rotation انجام نشد.
- **ریسک باقی‌ماندهٔ Log:** `/var/log/auth.log` خطوط 410، 420 و 422 (2026-12-21) شامل خطوط دستور `sudo` با متغیرهای محیطی MySQL تستی هستند (همان Setup موقت؛ بدون GitHub Token/Private Key/داده Production). Log ممیزی تغییر داده نشد؛ پیشنهاد: پاک‌سازی/چرخش با تأیید مالک یا پذیرش ریسک با توجه به موقت‌بودن Credentialها. این فایل برای گروه `adm` (شامل `ciadmin`) خواندنی و برای `telar-runner` ناخواندنی است.
- **Backup/ACL:** پوشهٔ جدید `D:\WSL-Backups\2026-12-22` با ACL محدود `Ideal`/`SYSTEM`/`Administrators` ساخته شد. والد قدیمی `D:\WSL-Backups` دارای `Everyone:(F)` است و فایل قدیمی `Ubuntu-ext4-backup.vhdx` (1,465,909,248 بایت، 2026-12-19) با ACL قدیم باقی مانده و به‌عنوان Restore Point تأیید نشده است؛ پیشنهاد مالک: محدودسازی ACL یا حذف کپی قدیمی.
- **Backup کامل حاوی Credential است:** Archive کامل WSL شامل `.credentials` Runnerها و داده‌های میزبان است؛ فقط روی فضای محلی محدود نگهداری شود و هرگز Commit/Upload/Attach نشود.
- **شبکه و OpenCode:** فایروال Windows در سه Profile فعال؛ OpenCode فقط روی Loopback؛ Portهای 22/3306/3389/5985 باز نیستند؛ WSL فقط `systemd-resolved` و `containerd` روی Loopback Listen می‌کنند. Probe ساخت Task موقت S4U با `Access is denied` رد شد؛ Session فعال، PID 5724، Log دو‌خطی و Pairing دست‌نخورده ماند.
- **ریسک شناخته‌شدهٔ Docker Group:** عضو `docker` بودن `telar-runner` در داخل VM عملاً معادل Root در VM است؛ بدون جایگزین آزمایش‌شده حذف نشد و به‌عنوان ریسک مستند باقی است.

## D. Backup و Recovery

- **Script تکرارپذیر:** `scripts/backup-msi-wsl.ps1` با Parser PowerShell 5.1 (0 خطا). این Script قبل از Export وضعیت Busy بودن Runnerهای `msi-wsl-*` را از GitHub بررسی می‌کند، حداقل فضای آزاد را الزام می‌کند، ACL پوشهٔ تاریخ‌دار را محدود می‌کند، `wsl --export --format` را اجرا می‌کند، SHA-256 و فایل `.sha256` می‌سازد و حالت `-VerifyOnly` دارد.
- **Backup کامل تازه:** `D:\WSL-Backups\2026-12-22\Ubuntu-2026-12-22.tar.gz`؛ اندازه `3,034,368,000` بایت؛ SHA-256 `dd14d8b6bc726d20e7dc2ff2bf2919313b32960526e7b7170c78822678b3b37c`؛ شروع `15:21:10`، ایجاد Archive در `15:52:28` و پایان `15:54:36` (Export حدود 31.7 دقیقه / 1899.5 ثانیه)؛ فایل‌های `README.txt` و `.sha256` ساخته شدند. ACL پوشهٔ تاریخ‌دار فقط `Ideal`/`SYSTEM`/`Administrators` است (بدون `Everyone`). لیست `tar.exe -tzf` با `rc=0` در 98.7 ثانیه انجام شد: 180,092 عضو؛ وجود `.credentials` و فایل‌های حیاتی تأیید شد. این Archive حاوی Credential است و فقط باید محلی و محدود نگه داشته شود. تلاش‌های قطع‌شدهٔ قبلی (Partialهای 644,689,920 و 1,254,420,480 بایت) حذف شدند و Archive نهایی سالم است.
- **اعتبارسنجی Checksum:** `backup-msi-wsl.ps1 -Format tar.gz -VerifyOnly` با `VERIFY OK` و Exit `0`؛ اندازه و SHA-256 دقیقاً مطابق فایل `.sha256` بود.
- **آزمون بازیابی غیرمخرب:** هشت فایل پیکربندی از Archive در پوشهٔ موقت محدود استخراج و SHA-256 آن‌ها با WSL زنده مقایسه شد و همه دقیقاً برابر بودند: `/etc/wsl.conf`، `/etc/passwd`، `/etc/group`، Unit سرویس Runner اوتراق، `override.conf`، `.runner` اوتراق، `/home/ciadmin/.bash_history` و هدف Symlink `/usr/lib/os-release` (410 بایت، SHA-256 `cf72627ff81aef345d0a9f3807eb80f1035e0f80fe2932d12d94efc02fd68104`). `/etc/os-release` یک Symlink است و هدف آن بررسی شد. `.credentials` در Archive وجود داشت اما عمداً استخراج/خوانده نشد. پوشهٔ موقت پس از بررسی حذف شد.
- **محدودیت آزمون Boot کامل:** بازیابی و Boot یک کپی از Distro روی همین میزبان اجرا نشد، چون سرویس‌های Docker و چهار Runner با نام‌های تکراری شروع می‌شوند و Risk تداخل/Eviction Runnerهای فعال وجود دارد. روش امن مالک: Import روی میزبان/شبکهٔ ایزوله، یا غیرفعال/حذف کردن Runner Unitها پیش از اولین Boot کپی بازیابی‌شده، سپس بررسی systemd/Docker/Node/PHP/MySQL و در نهایت ثبت/شروع یک Runner. Backup قدیمی VHDX (1.46 GB) تأیید‌شده نیست.
- **Rollback/Retention:** Script فایل‌های قبلی را حذف نمی‌کند؛ Backupهای تاریخ‌دار نگه داشته می‌شوند. پس از تأیید Backup جدید، مالک می‌تواند کپی قدیمی VHDX را پس از بررسی و محدودسازی ACL حذف یا آرشیو کند.

## E. زنجیرهٔ ابزار توسعه (Development Toolchain)

| ابزار | نسخه/وضعیت | یادداشت |
| --- | --- | --- |
| Node.js / npm | `24.24.0` LTS / `11.21.3` | نصب رسمی با SHA-256 OK در `/usr/local/lib/nodejs/...`؛ Symlink در `/usr/local/bin`؛ قابل استفاده برای `telar-runner`؛ Node ویندوز `24.7.0` بدون تغییر |
| PHP / Composer | `8.5.4` / موجود | Extensionهای لازم (`pdo_mysql`, `mbstring`, `xml`, `gd`, `intl`, `zip`, `bcmath`, `pdo_sqlite`, ...) تأییدشده |
| Python | `3.14.4` | برای Validator مستندات؛ `pip3` نصب نشد چون CI فعلی Package نصب نمی‌کند |
| Docker / Compose | `29.1.3` / `2.40.3` | MySQL تستی از طریق Container ECR و `docker exec`/PDO؛ MySQL Client بومی لازم نبود |
| Git / gh | `2.53.0` / `2.108.0` | موجود و تأییدشده |
| jq / make / gcc / openssl / curl | `1.8.1` / `4.4.1` / `15.2.0` / `3.5.5` / `8.18.0` | موجود و تأییدشده (2026-12-22) |
| pip3 / MySQL Client | نصب‌نشده | نیاز واقعی فعلی وجود ندارد؛ برای آینده در صورت نیاز بررسی شود |

| Snapshot پروژه | دستور | نتیجه |
| --- | --- | --- |
| Otragh (`cf9f575646c5`) | `npm ci --no-audit --no-fund` | PASS، 29 ثانیه |
| Otragh | `npm run lint` (`tsc --noEmit`) | PASS، 9 ثانیه (Lint اولیه به‌دلیل کپی‌نشدن پوشهٔ `server/` خطا داد؛ پس از کپی کامل PASS شد) |
| Otragh | `npm test` | PASS — 181 تست، 42 Suite، 0 خطا، 5.37 ثانیه |
| Otragh | `npm run build` | PASS، 13.35 ثانیه؛ `dist` = 4,318,238 بایت؛ فقط هشدار Chunk بزرگ‌تر از 500 kB |
| Otragh | `npm audit` | 3 Moderate، 0 High، 0 Critical |
| Dama PR #45 (`863a42e79a`) | `npm ci` + `npm audit` | PASS، 75 ثانیه؛ 0 آسیب‌پذیری |
| Dama PR #45 | `npm test` | PASS — 25 تست، 0 خطا، 162 میلی‌ثانیه؛ هشدار `MODULE_TYPELESS_PACKAGE_JSON` |
| Dama PR #45 | `npm run lint` / `npm run typecheck` | PASS / PASS (5s / 2s)؛ هشدار Deprecated بودن ESLint 9.39.5 |
| Dama PR #45 | `npm run build` | PASS، 30 ثانیه؛ 11 Route (Next.js 16) |

- تمام کپی‌های آزمایشی `/root` و Cache مربوط به npm پس از ثبت شواهد حذف شدند. این تست‌ها محلی‌اند؛ PR #45 همچنان Draft/DIRTY است و CI دقیق Head را جایگزین نمی‌کنند.

## F. Engineering System

- **PR #42 (Skills Architecture):** شاخهٔ `feat/company-skills-architecture-v2` با Commit جدید `bc492c010ddd7d5587d40689016964b8c2715d08` (رفع Newlineهای ناقص در 20 فایل) به‌روزرسانی شد. اعتبارسنجی محلی در WSL: `validate_docs.py` → «Validated 115 Markdown files» PASS؛ `validate_skills.py` → 38 Skill یکتا، 0 خطای ساختاری، PASS (فقط بررسی ساختاری؛ رفتار/Trigger آزمون نشده). Run `51041988239` به‌علت Billing حساب GitHub پیش از شروع Job شکست خورد (Annotation رسمی Billing/Spending Limit).
- **PR #41 (POL-20):** شاخهٔ `docs/pol-20-agent-api-efficiency` با Commit `6bb970a55f6b31ff63ba4ab4c93a13c21aee2a35` (سه Newline ناقص) به‌روزرسانی شد. اعتبارسنجی محلی: 85 فایل Markdown PASS. Run `51042522998` نیز با همان Annotation Billing پیش از اجرا شکست خورد.
- **رابطهٔ POL-20 و Skills:** PR #42 بر پایهٔ شاخهٔ PR #41 (`docs/pol-20-agent-api-efficiency`) است، نه `main`؛ هر دو باز و تأییدنشده‌اند. بنابراین نباید POL-20 را «پذیرفته/لازم‌الاجرا» یا Skills را «فعال در همهٔ پروژه‌ها» اعلام کرد. ترتیب بازبینی/ادغام و ارزیابی رفتار Skillها (Trigger/Inputs/Outputs در عمل) نیازمند تصمیم مالک است.
- **به‌روزرسانی مستندات این فاز روی شاخهٔ PR #43:** پروفایل‌های `docs/projects/otragh.md` (نسخه 0.3.0)، `dama-gostar.md` (نسخه 1.1.0)، `sania-elevator.md` (نسخه 0.2.0)، `docs/projects/README.md`، بخش 12 Runbook، Addendum نهایی همین گزارش و Script پشتیبان اضافه/به‌روزرسانی شد. Commit این به‌روزرسانی در شاخهٔ PR #43 ثبت شد (Commit والد `740a47ed0f`؛ SHA نهایی در کامنت PR #43/گزارش تحویل). اعتبارسنجی محلی: Validated 86 Markdown files: local links and whitespace checks passed..
- **بازبینی ساختاری Skills:** Validator فعلی فقط ساختار (Frontmatter، ورودی/Workflow/Guardrail/Output و لینک‌ها) را بررسی می‌کند؛ پوشش واقعی Triggerها و کیفیت خروجی‌ها با تست رفتاری/بازبینی انسانی سنجیده شود. این محدودیت در خروجی Validator نیز صریح ذکر شده است.

## G. GitHub و CI/CD

| مخزن | وضعیت شاخه/PR | نتیجه و علت |
| --- | --- | --- |
| engineering-system | `main` = `67de0bb7092f`؛ PR #44 OPEN/CLEAN Head `263de2620c`؛ PR #43 OPEN/Draft/UNSTABLE با Head جدید پس از Commit مستندات (Commit والد `740a47ed0f`؛ SHA نهایی در کامنت PR #43)؛ PR #42 Head `bc492c01`؛ PR #41 Head `6bb970a5` | PR #44 روی `[self-hosted, linux-ci, engineering-system]` موفق؛ PR #43/42/41 و PRهای #40/#39/#34/#25 تحت تأثیر Billing Hosted Runner (Annotation رسمی)؛ هیچ Merge/Close انجام نشد |
| otragh | `main` = `f5dc318fea84`؛ `develop` = `32b75892b033`؛ `security/remediate-composer-advisories` = `cf9f575646c5`؛ PR #296 OPEN/CLEAN `0e886ebd79`؛ PR #294 OPEN/CLEAN `1c0f96bd9e`؛ PR #293 OPEN/UNSTABLE `23783a0bc0` | Run `51021473944` SUCCESS (هر سه Gate)؛ PR #296/294 روی Runner سلف‌هاستد موفق؛ PR #293 به‌علت Billing Hosted؛ Issue #295 باز |
| hossein-mahdavi-services | `main` = `6e49e40ab1df`؛ PR #61 OPEN/UNSTABLE `4d2edbd5fe`؛ PR #45 OPEN/Draft/DIRTY `863a42e79a` | PR #61: `Documentation integrity` روی Runner سلف‌هاستد SUCCESS، اما External Status وابسته به Vercel «Deployment was blocked»؛ PR #45: تست/بیلد محلی PASS، Checkهای Hosted به‌علت Billing FAILURE؛ PR #45 نیازمند رفع Conflict است |
| sania-elevator-platform | `main` = `6c6c5dee6c61`؛ PR #5 OPEN/CLEAN `ee65037913`؛ PR #6 OPEN/CLEAN `d4dada282c` | PR #6 روی `[self-hosted, linux-ci, sania-elevator-platform]` با Runهای `50778930361`/`50778930801` SUCCESS؛ مخزن فقط مستندات Discovery دارد |

- **علت شکست Checkهای Hosted:** Annotation رسمی GitHub روی Runهای PR #43 (`51031145268`)، PR #42 (`51041988239`) و PR #41 (`51042522998`) عبارت «The job was not started because recent account payments have failed or your spending limit needs to be increased» است. این شکست زیرساخت Billing است، نه شکست Validator/Markdown/کد؛ هیچ Commit خالی برای Retrigger ایجاد نشد و هیچ Gate حذف/تضعیف نشد.
- **وضعیت Runnerها:** هر چهار Runner MSI آنلاین/Idle تأیید شدند؛ Runner مک آفلاین و خارج از دامنه است. برچسب‌های `telar-msi` تا اثبات Parity مک حفظ شد.
- **Cross-Repo Concurrency:** همهٔ 9 Workflow اوتراق و Workflowهای مستندات/اسموک سه مخزن دیگر `concurrency` دارند. چون هر مخزن Runner مستقل دارد، Jobهای یک مخزن سریال می‌شوند اما GitHub بین مخازن صف مشترک ندارد. سیاست: حداکثر یک Job سنگین در کل میزبان؛ قبل از Dispatch، Idle بودن چهار Runner بررسی شود. قفل اختیاری `flock` روی `/home/telar-runner/ci-heavy.lock` با کاربر `telar-runner` آزمایش شد: در حالی که Holder فعال بود، تلاش غیرمسدودکننده با `rc=1` رد شد و Waiter با `-w 15` پس از 5 ثانیه با `rc=0` قفل را گرفت؛ مالکیت/مجوز فایل `telar-runner:telar-runner` و `644` بود. این قفل Advisory است و در هیچ Workflow فعال نشده؛ هیچ Workflow در این فاز تغییر نکرد.

## H. آمادگی پروژه‌ها (Project Readiness)

| پروژه | آمادگی فعلی | شواهد/شکاف‌ها |
| --- | --- | --- |
| **Otragh (اولویت)** | **آماده برای ادامهٔ توسعهٔ کنترل‌شده؛ NOT آماده برای Release/Production** | Backend: 397 تست + سه MySQL Gate در Run `51021473944` PASS؛ Frontend Snapshot `cf9f575`: 181 تست/tsc/build PASS، Audit 3 Moderate/0 High-Critical؛ PR #293 (محدودسازی Workflowهای حساس) باز؛ Issue #295 (Lockfile/Advisories Composer) باز و Lockfile عمداً Commit نشد؛ Production/Release یخ‌زده |
| Dama Gostar | PARTIAL؛ PR #45 آمادهٔ رفع Conflict/بازبینی | Snapshot `863a42e7` تست/بیلد/Audit محلی PASS؛ PR #45 Draft/DIRTY، فاقد QA مرورگر/دسترس‌پذیری؛ Backend/API/DB/Auth هنوز شروع نشده؛ PR #61 سلف‌هاستد سبز ولی Vercel Blocked؛ Hosting/Staging نامشخص |
| Sania Elevator | Discovery / Intake؛ بدون مجوز پیاده‌سازی | مخزن خصوصی فقط مستندات؛ PR #5 و #6 باز و Clean؛ Runner Smoke سبز؛ Stack/Scope/قرارداد نامشخص |
| Banoye Shomal / ResearchOS / Sheypoor Shomal / Hossein Mahdavi | BLOCKED یا خارج از تغییر این فاز | هویت مخزن/اختیار نامشخص؛ تغییری انجام نشد |

## I. Notion و مستندات

- در این نشست هیچ Tool/Token/دسترسی Notion موجود نیست؛ بنابراین هیچ به‌روزرسانی‌ای در Notion انجام نشد و ادعای Commit قبلی `8db7d40a` دربارهٔ ثبت Addendum در سه صفحهٔ Notion به‌صورت مستقل قابل تأیید نیست.
- مستندات مخزن Engineering System به‌روزرسانی و اعتبارسنجی محلی شدند؛ PR #43 باز/Draft است و Merge نشد. Run آن همچنان به‌علت Billing قرمز است.
- **متن آمادهٔ Paste برای Notion (پس از دسترسی مالک):** «2026-12-22/23 — MSI final readiness: CI/WSL/Docker/4 runners/MySQL gates operational (run 51021473944 SUCCESS). Node 24.24.0 LTS installed and verified; Otragh snapshot tests 181/181 + build PASS; Dama PR45 snapshot tests 25/25 + build PASS; apt upgrade completed; restricted WSL backup created (3,034,368,000 bytes, SHA-256 dd14d8b6…b3b37c) and non-destructive restore verified (8/8 config hashes matched; full boot restore not performed). Cold-boot 2026-12-23 confirmed WSL S4U autostart, keepalive and all 4 runners online; OpenCode S4U autostart remains unverified. Limitations: hosted CI billing block; Issue #295 open; Production/Release frozen; Notion update pending access. Decision: READY WITH DOCUMENTED LIMITATIONS.»

## J. شواهد و شاخص‌های کلیدی (Evidence)

- **MySQL:** Run `51021473944` / Job `157522296083` / Head `cf9f575646c58e37804aef85919e2ff812e142cd`؛ 397 تست غیرMySQL + Gateها؛ Container موقت `msi-audit-20261222-mysql` healthy در 30s، `migrate:fresh` 15s، حذف کامل.
- **Runners:** چهار Runner نسخهٔ `2.339.1`؛ Online/Idle در 2026-12-22؛ Unitها active/enabled؛ `systemd running failed=0`.
- **Toolchain:** Node `v24.24.0` / npm `11.21.3` با SHA-256 OK؛ PHP `8.5.4`؛ Python `3.14.4`؛ Docker `29.1.3`/Compose `2.40.3`.
- **Security:** History 556→552، `MYSQL_ROOT_PASSWORD=` count=0، PowerShell History 745 خط/0، Sanitized Bundle 6 فایل/0؛ Auth.log 3 خط تاریخی تستی (بدون مقدار چاپ‌شده).
- **PR/Commitها:** PR #42 `bc492c010ddd7d5587d40689016964b8c2715d08`؛ PR #41 `6bb970a55f6b31ff63ba4ab4c93a13c21aee2a35`؛ PR #43: Commit جدید شاخه پس از `740a47ed0f` (SHA نهایی در کامنت PR #43/گزارش تحویل)؛ PR #44 `263de2620cdad16b6428b677a9ea6d9f11d61419`.
- **Backup:** `D:\WSL-Backups\2026-12-22\Ubuntu-2026-12-22.tar.gz`؛ `3,034,368,000` بایت؛ SHA-256 `dd14d8b6bc726d20e7dc2ff2bf2919313b32960526e7b7170c78822678b3b37c`؛ 180,092 عضو؛ `VerifyOnly` = `VERIFY OK` / Exit `0`؛ بازیابی غیرمخرب 8/8 هش پیکربندی برابر؛ Boot کامل Import انجام نشد؛ ACL تاریخ‌دار محدود (`Ideal`/`SYSTEM`/`Administrators`).
- **Taskها:** `Telar-OpenCode-Service-Autostart` LastRun `2026-12-23 10:52:22` Result `0` (Listener فعلی PID `9628`، شروع `11:02:31` از مسیر Roaming؛ شروع توسط S4U اثبات نشده)؛ `Telar-WSL-Ubuntu-Developer-Autostart` LastRun `2026-12-23 10:52:22`، State `Running`، LastTaskResult `267009` (`0x41301` = Task در حال اجرا)؛ WSL `/sbin/init` در `10:55:55`، Keepalive در `10:56:11`، اتصال Runners در `10:56:49–10:56:53`؛ `systemctl is-system-running` = `running`، failed=`0`، Docker/containerd و چهار Runner Unit فعال؛ OpenCode Listener فقط `127.0.0.1:28894` و API Session بدون احراز هویت `401`.
- **Notion:** در دسترس نبود؛ صفر تغییر.

## K. ریسک‌های باقی‌مانده و اقدامات مالک (Remaining Risks)

| شدت | ریسک | وضعیت/اقدام مالک |
| --- | --- | --- |
| **Critical** | مورد بحرانیِ فعالِ تأییدشده‌ای یافت نشد | هیچ Production Action انجام نشد؛ Release/Production یخ‌زده باقی است |
| **High** | بوت خودکار OpenCode در S4U اثبات‌نشده است (Task Result=`0`، اما Log فاقد «starting» و Listener از Session/مسیر Roaming شروع شده)؛ بوت سرد WSL S4U در 2026-12-23 PASS شد | پس از تأیید مالک، Reboot آزمایشی و بررسی Log/Listener بدون اجرای دستی؛ یا اصلاح/ثبت مجدد Task با دسترسی Elevated و Logging |
| **High** | بدهی/محدودیت Billing حساب GitHub برای Hosted Runners: Checkهای PR #43/#42/#41/#293/#45 و ... | اصلاح Billing توسط مالک یا انتقال Workflowها به مسیر Self-Hosted با PR و تست؛ Gateها حذف/تضعیف نشوند |
| **High** | Issue #295 و آسیب‌پذیری‌های Composer در Otragh؛ Lockfile عمداً Commit نشده؛ PR #293 محدودسازی Workflowهای حساس باز است | PR جداگانه برای Lockfile پس از Audit/Diff و اجرای مجدد Gateها؛ بازبینی/تصویب PR #293؛ Production ممنوع |
| **Medium** | آزمون Boot کامل Restore انجام نشد؛ Backup کامل شامل Credential است؛ VHDX قدیمی 1.46 GB تأیید/محدود نشده؛ ACL والد Backup `Everyone:(F)` | محدودسازی ACL/حذف کپی قدیمی؛ Drill بازیابی روی Host/Network ایزوله با تأیید مالک؛ نگهداری Backup فقط روی فضای محدود |
| **Medium** | `auth.log` شامل 3 خط دستور تاریخی با Credential تستی MySQL است | پاک‌سازی/چرخش با تأیید مالک یا پذیرش مستند؛ Credentialهای تستی موقت بودند |
| **Medium** | Docker Group ≈ Root در VM؛ 2 Volume جدید و 12 منبع قدیمی/Image Dangling/Container متوقف قابل پاک‌سازی‌اند | حذف فقط با تأیید صریح مالک؛ `docker system prune -a --volumes` ممنوع |
| **Medium** | PR #45 (Dama) DIRTY و فاقد QA مرورگر/دسترس‌پذیری؛ PR #61 با Vercel Blocked | رفع Conflict/Rebase و افزودن QA واقعی؛ تصمیم مالک برای Vercel؛ Backend/API همچنان مسدود |
| **Medium** | 6 بستهٔ Mesa ارتقا نیافت؛ Runtime به‌روزرسانی‌شدهٔ systemd تا Boot بعدی فعال کامل نمی‌شود | در پنجرهٔ تأییدشدهٔ نگهداری بررسی شود؛ فعلاً سرویس‌ها سالم‌اند و Reboot نشد |
| **Medium** | Notion در دسترس نیست؛ POL-20 و Skills Architecture هر دو باز/تأییدنشده‌اند و رفتار Skillها آزمون نشده | دسترسی Notion و بازبینی/تعیین ترتیب ادغام PR #41/#42؛ ارزیابی رفتاری Skillها |
| **Low** | 3 آسیب‌پذیری Moderate در npm Audit اوتراق؛ هشدار Chunk بزرگ Vite؛ هشدارهای TypeScript/ESLint در Dama | Triage جداگانه در پروژه‌ها؛ مانع Gateهای فعلی High/Critical نیست |
| **Low** | Runner مک آفلاین و خارج از دامنه؛ PRها منتظر بازبینی/ادغام مالک | پس از تأیید مالک، Parity برچسب‌ها و Smoke مک بررسی شود؛ هیچ Merge خودکاری انجام نشود |

## L. تصمیم نهایی (Final Decision)

**تصمیم: `READY WITH DOCUMENTED LIMITATIONS`**

| معیار | نتیجه |
| --- | --- |
| زیرساخت CI فعلی MSI (WSL/Docker/Runner/MySQL/Isolation) | **PASS** (عملیاتی و با Job واقعی تأییدشده) |
| امنیت پایه (History پاک‌سازی‌شده، Secret Scan، Firewall، Loopback) | **PASS با محدودیت‌های مستند** (Docker Group/Root، Auth.log تاریخی، ACL والد Backup) |
| Backup و Recovery | **PASS برای Backup/Verify و Restore غیرمخرب؛ PARTIAL برای Boot کامل**؛ نیازمند Drill ایزوله با تأیید مالک |
| Toolchain توسعه | **PASS** (Node/PHP/Python/Docker و تست‌های Build/Test Otragh و Dama) |
| Engineering System و مستندات | **PASS محلی؛ CI Hosted مسدود** (PRها باز) |
| آمادگی پروژه‌ها | Otragh: ادامهٔ توسعه با شرایط؛ Dama: PARTIAL؛ Sania: Discovery |
| بوت خودکار Cold Boot | **WSL/CI: PASS (آزمون بوت 2026-12-23)**؛ **OpenCode S4U: NOT VERIFIED** |
| Production/Release | **NOT AUTHORIZED / FROZEN** |
| Notion | **BLOCKED** (عدم دسترسی؛ متن آماده ارائه شد) |

این تصمیم به‌معنای «آماده برای استفادهٔ عملیاتی فعلی با محدودیت‌های ثبت‌شده» است؛ **به‌معنای آمادگی برای بوت خودکار OpenCode بدون دخالت، ادغام PRها، انتشار Production یا تأیید ادعاهای Notion نیست.** بوت سرد WSL/CI در 2026-12-23 با شواهد S4U تأیید شد؛ تنها معیار باقی‌ماندهٔ بوت خودکار، راه‌اندازی OpenCode از طریق S4U است که تا آزمون/اصلاح آن **NOT READY** است.

## M. تحویل توسعهٔ Otragh (Otragh Development Handoff)

- **وضعیت فعلی:** `main` = `f5dc318fea84`، `develop` = `32b75892b033`؛ شاخهٔ امنیتی `security/remediate-composer-advisories` = `cf9f575646c5` با Run موفق `51021473944`. PR #294 و #296 باز/Clean؛ PR #293 باز/Unstable به‌علت Billing؛ Issue #295 باز؛ Production/Release یخ‌زده.
- **گام‌های بعدی پیشنهادی:**
  1. **Issue #295:** تغییرات Security Remediation را در PR جداگانه و با بازبینی Diff/Advisory بازبینی کنید؛ Lockfile را فقط پس از Audit کامل Commit کنید و هر سه MySQL Gate را بدون تغییر تست‌ها دوباره اجرا کنید.
  2. **PRها:** PR #293 (محدودسازی Workflowهای حساس به Refs معتبر)، PR #294 (مستندات CI) و PR #296 (Runner Smoke) را بازبینی کنید؛ مسیر رفع Billing Hosted یا انتقال Workflowها به Self-Hosted را تعیین کنید.
  3. **توسعهٔ روزمره:** از `develop` شاخهٔ موضوعی بسازید؛ در WSL از Node `24.24.0`/npm `11.21.3` و PHP `8.5.4` استفاده کنید. فرمان‌های Frontend: `npm ci`، `npm run lint`، `npm test`، `npm run build`؛ برای Backend از Scriptهای پروژه و MySQL تستی tmpfs استفاده کنید و تست‌ها را حذف/تضعیف نکنید.
  4. **Runner و هم‌زمانی:** برای Jobهای Self-Hosted فعلی از Labelهای `[self-hosted, Linux, X64, otragh, telar-msi]` استفاده کنید؛ برای مهاجرت آینده به استاندارد `[self-hosted, linux-ci, otragh]` ابتدا Parity مک و تست Workflow لازم است. پیش از Job سنگین، Idle بودن چهار Runner را بررسی و فقط یک Job سنگین را هم‌زمان اجرا کنید (اختیاری: `flock`).
  5. **مستندات:** پس از هر تغییر، پروفایل `docs/projects/otragh.md` و Issue/PR را به‌روزرسانی کنید؛ برای Staging/Production، پیش از هر اقدام، Approval دقیق مالک با SHA/Environment/Scope و Preflight/QC بگیرید. هیچ تغییر Production، Payment/SMS واقعی یا Cron/Env بدون تأیید مجاز نیست.
- **Rollback/پایداری:** تغییرات مستندات در PR #43 با `git revert <commit>` برگشت‌پذیرند؛ نصب Node از طریق حذف Symlink/دایرکتوری نسخه قابل Rollback است؛ بسته‌های Ubuntu در `/var/log/apt/history.log` ثبت‌اند و Backup کامل مسیر بازیابی میزبان است؛ History پاک‌سازی‌شده قابل بازگردانی نیست (مقادیر تستی حذف‌شده عمداً نگه داشته نشدند).

---

# N. آدندوم نهایی 2026-12-23 — سخت‌سازی OpenCode، وضعیت چهارگانهٔ iPhone، اصلاح نام‌گذاری و Runbook مک/UTM

این آدندوم شواهد تاریخ‌دار تازه را ثبت می‌کند و بخش‌های A تا M بالا را نقض نمی‌کند؛ هر جا وضعیتی هنوز اثبات نشده، با `NOT VERIFIED` مشخص شده است. در این مأموریت هیچ Reboot/Logoff، اتصال به مک، Merge/Approve/Close PR، حذف Volume/Image/Backup، Pairing/QR جدید، باز کردن Port/Firewall یا Tunnel جدید و Secret Rotation انجام نشد.

## N.1 سخت‌سازی Wrapper راه‌اندازی OpenCode

- فایل `C:\Users\Ideal\Documents\OpenCode-Backups\2026-12-21\start-opencode-service.ps1` (که Action تسک `Telar-OpenCode-Service-Autostart` مستقیماً به آن اشاره می‌کند) به `start-opencode-service.ps1.bak-20261223` نسخه‌برداری شد و سپس در همان مسیر سخت‌سازی شد؛ نیازی به ثبت مجدد Task نبود و Task موجود دست‌نخورده ماند.
- تغییرات Wrapper: ترجیح CLI مسیر Roaming (`AppData\Roaming\rune-opencode.stable\cli\...\opencode-cli.exe`) با Fallback به Local Programs؛ ثبت Log برای هر تصمیم راه‌اندازی/Probe/Already-listening با بهترین تلاش و بدون توقف سرویس در صورت خطای Log؛ Probe پورت با .NET Socket؛ حلقهٔ نگه‌داشتن Task تا زمان اجرای `serve --service` با Retry 10 ثانیه‌ای برای خروج‌های غیرمنتظره از جمله Exit Code صفر.
- اعتبارسنجی 2026-12-23: Parse با PowerShell 5.1 AST = 0 خطا. اجرای مستقیم Wrapper در `11:59:46`: ثبت `service already listening on 28894; exiting (user=DESKTOP-GNMT8VB\Ideal)`. اجرای `-ProbeOnly` در `11:59:48`: ثبت `opencode v2.6.6` و مسیرهای State/Data/Config. فراخوانی `Start-ScheduledTask` در `11:59:56`: Action تسک اجرا شد و همان خط Listening را ثبت کرد؛ در زمان بررسی `State=Ready`، `LastRun=2026-12-23 11:59:29`، `LastTaskResult=0`.
- Listener فعال PID `9628` (شروع `11:02:31` از Session تعاملی، مسیر Roaming) و Pairing/نشست موجود دست‌نخورده باقی ماند. `http://127.0.0.1:28894/` محلی = HTTP 200؛ `/api/session` بدون احراز هویت = HTTP 401؛ شنود فقط روی `127.0.0.1:28894`.
- **بوت سرد OpenCode هنوز NOT VERIFIED است:** Task در بوت `10:52:22` اجرا شد و `LastTaskResult=0` داشت، اما Log آن بوت فاقد خط `starting OpenCode background service` است و Listener فعلی از Desktop/Interactive Session آغاز شده است. آزمون قطعی نیازمند Reboot با تأیید مالک و بدون اجرای دستی/تعاملی OpenCode است؛ پس از آن باید وجود خط شروع در `C:\Users\Ideal\.local\state\opencode\autostart-service.log` و PID/Session/Parent پروسهٔ Listener بررسی شود. Rollback Wrapper: جایگزینی فایل با نسخهٔ `.bak-20261223`.

## N.2 وضعیت چهارگانهٔ iPhone (جداگانه و بدون PASS ترکیبی)

| وضعیت | نتیجه 2026-12-23 | شاهد / محدودیت |
| --- | --- | --- |
| Server Running | **PASS** | سرویس `opencode v2.6.6` فقط روی `127.0.0.1:28894` شنود می‌کند؛ PID `9628`؛ `GET /` محلی = 200؛ `GET /api/session` بدون احراز هویت = 401؛ `opencode-cli service status` = `http://127.0.0.1:28894` |
| Network Reachable | **NOT VERIFIED** | هیچ تست فیزیکی از iPhone انجام نشد. پروسهٔ سرویس اتصالات Outbound TLS به Cloudflare دارد و `service get remote` = `true` است، اما این به‌تنهایی دسترسی‌پذیری از گوشی را اثبات نمی‌کند |
| Authentication Successful | **NOT VERIFIED** | در این پاس تست ورود/Pairing جدید انجام نشد. مالک در 2026-12-22 کارکرد موبایل را تأیید کرده بود، اما شاهد فنی تازه‌ای در این پاس ثبت نشده است |
| iPhone Connection Verified | **NOT VERIFIED** | هیچ مدرک تازه از دستگاه iPhone (Session/اتصال واقعی) ثبت نشد؛ Pairing/QR جدید ساخته نشد و نشست موجود حفظ شد |

هیچ تغییر Firewall، Portproxy، Tunnel یا Network Exposure انجام نشد. والد Backup `D:\WSL-Backups` در 2026-12-23 با ACL محدود شد (14 فایل پردازش‌شده، 0 خطا) اما VHDX قدیمی همچنان تأییدشده نیست و پاک‌سازی/تصمیم آن با مالک است.

## N.3 اصلاح نام‌گذاری محصول و حفظ نام شرکت

- ارجاع‌های محصول در گزارش نهایی و Runbook MSI از `Otagh` به **`Otragh`** اصلاح شد؛ در گزارش 14 ارجاع محصول (از 16 `Otagh` اولیه، با حفظ 2 ارجاع نام شرکت) و در Runbook 4 ارجاع محصول اصلاح شدند. نام شرکت `Telar Otagh Lab` دقیقاً در دو نقطهٔ گزارش (عنوان ابتدایی و بند مقدمهٔ بخش پایانی) حفظ شد و جایگزینی کورکورانه انجام نشد.
- بررسی مجدد درخت کاری: هیچ `Otagh` باقی‌مانده‌ای به‌جز ارجاع‌های نام شرکت `Telar Otagh Lab` (از جمله توضیح همین اصلاح) وجود ندارد؛ `Otagh` در Runbook فقط داخل نام شرکت در همین توضیح آمده است.
- ناسازگاری Baseline: بیشتر مستندات پایهٔ مخزن `Telar Otragh Lab` را به‌کار می‌برند، در حالی که گزارش اولیه `Telar Otagh Lab` داشت. چون این دو نام شرکت با هم متفاوت‌اند و تصمیم مالک دربارهٔ نام قانونی/شرکتی لازم است، این ناسازگاری فقط ثبت شد و جایگزینی سراسری نام شرکت انجام نشد.

## N.4 وضعیت CI خودمیزبان و PRها (بدون Merge/Approve/Close)

| مخزن / PR | Head | مسیر Runner / Check | وضعیت 2026-12-23 |
| --- | --- | --- | --- |
| `engineering-system` PR #44 | `263de2620cdad16b6428b677a9ea6d9f11d61419` | `[self-hosted, linux-ci, engineering-system]` | `Validate documentation` = **SUCCESS**؛ Merge State = CLEAN؛ باز و منتظر تأیید مالک؛ تنها تغییر آن `.github/workflows/docs-quality.yml` است |
| `engineering-system` PR #43 | `ffca734563a08c4168d6708f7991953059eac31d` + Commit مستندات این پاس | `ubuntu-latest` (بدون تغییر Workflow در این پاس) | Check همچنان به‌علت Billing/Spending Limit حساب GitHub پیش از اجرای Job شکست می‌خورد؛ تغییر Workflow در PR #43 عمداً نگه داشته نشد تا با PR #44 تکراری/متعارض نباشد |
| `hossein-mahdavi-services` PR #61 | `4d2edbd5fe...` | `[self-hosted, linux-ci, hossein-mahdavi-services]` | `Documentation integrity` = **SUCCESS**؛ Checkهای خارجی Vercel همچنان نامشخص/Blocked؛ Merge State = UNSTABLE؛ باز |
| `sania-elevator-platform` PR #6 | `d4dada282c...` | `[self-hosted, linux-ci, sania-elevator-platform]` | Smoke = **SUCCESS**؛ CLEAN؛ باز |
| `otragh` PR #296 / #294 | `0e886ebd79...` / `1c0f96bd9e...` | Smoke سلف‌هاستد / مستندات | باز و CLEAN؛ بدون Merge |
| `otragh` PR #293 | `23783a0bc0...` | Workflowهای حساس/انتشار روی Hosted | UNSTABLE؛ Checkهای `Format, analyse, migrate, test` و E2E harness با شکست Hosted/Billing ثبت شده‌اند؛ محدودسازی Refs حساس باز است؛ به Self-Hosted منتقل نشد چون نیازمند بازبینی امنیتی/تست Mac و PR جداگانه است |
| `otragh` PR #290 (Draft) | `3da85846c6...` | Private-runner MySQL draft | باز/Draft؛ مسیر جایگزین برای انتقال Workflow سنگین MySQL است؛ بدون Merge |

- جمع‌بندی مهاجرت: مسیرهای سبک مستندات/اسموک برای engineering-system، Dama، Sania و Otragh (Smoke) روی Runnerهای خودمیزبان تأیید شده‌اند. Workflowهای سنگین MySQL، Playwright E2E، cPanel/Release و Promotion در Otragh و Workflowهای feature در Dama در این پاس به Self-Hosted منتقل نشدند؛ انتقال آن‌ها باید در PR جداگانه با بازبینی امنیتی، سازگاری Architecture/Resource Mac و شاهد Run دقیق SHA انجام شود. هیچ Gate حذف/تضعیف نشد و هیچ Fallback به Hosted اضافه نشد.
- GitHub Billing همچنان علت شکست Checkهای Hosted است؛ راه‌حل ساختاری، تصویب و Merge PR #44 توسط مالک و سپس مهاجرت‌های جداگانه است، نه ارسال Commit خالی برای Retrigger.

## N.5 Runbook مک/UTM

- سند جدید [docs/mac-utm-self-hosted-runner-runbook-2026-12-23.md](mac-utm-self-hosted-runner-runbook-2026-12-23.md) اضافه شد. این سند فقط برنامهٔ دستی است و صراحتاً می‌گوید مک در این مأموریت متصل، نصب، اجرا یا تغییر داده نشد.
- پوشش سند: معماری UTM رایگان، ساخت VM اوبونتو، سخت‌سازی Guest، Docker/PHP/Node/Python، حساب `telar-runner`، عدم کپی `.credentials` از MSI، ثبت Repository-scoped با Token تازه، برچسب‌های مشترک `[self-hosted, linux-ci, <repo>]`، ممنوعیت `msi`/`telar-msi` روی مک و `mac` روی Workflow مشترک، سازگاری ARM64/X64، سیاست یک Job سنگین، Failover، تأیید Smoke با Run ID/SHA، Rollback/Decommission و قالب ثبت شواهد.
- محدودیت: Mac و Runner موجود `telar-private-ci-otragh` (آفلاین، Otragh-scoped) بررسی نشدند؛ هیچ ادعای آمادگی مک، Cold Boot مک یا Parity برچسب‌ها ثبت نشد.

## N.6 اعتبارسنجی و اقدامات باقی‌مانده برای مالک

- اعتبارسنجی محلی مستندات: `python3 scripts/validate_docs.py` در WSL → `Validated 87 Markdown files: local links and whitespace checks passed.` (پس از افزودن Runbook مک و به‌روزرسانی گزارش/Runbook).
- شواهد این آدندوم: زمان بررسی محلی 2026-12-23 حدود `12:03–12:10` (UTC+03:30)؛ Taskها: WSL `Running/267009` (طبیعی)، OpenCode `Ready/0`؛ چهار Runner فعال/آنلاین؛ `systemctl is-system-running` = `running`؛ `failed=0`؛ Docker/containerd و چهار Unit فعال. Commit مستندات این پاس روی شاخهٔ PR #43 با SHA دقیق در کامنت همان PR ثبت می‌شود.
- اقدامات مالک (به‌ترتیب پیشنهادی): (1) بازبینی/تصویب PR #44 برای مسیر مستندات، یا اصلاح Billing؛ (2) Reboot با تأیید مالک برای اثبات بوت خودکار OpenCode از S4U و بررسی Log جدید؛ (3) تأیید نهایی اتصال iPhone در چهار وضعیت جداگانه با شاهد واقعی؛ (4) بازبینی PR #293/#290/#296/#294 و تصمیم دربارهٔ Lockfile/Issue #295 و PRهای Dama؛ (5) تصمیم دربارهٔ نام شرکت `Telar Otagh Lab` در برابر `Telar Otragh Lab`؛ (6) اجرای Runbook مک توسط اپراتور حاضر در مک و ثبت شواهد؛ (7) تصمیم دربارهٔ پاک‌سازی Docker/Volumeها، VHDX قدیمی، `auth.log` و 6 بستهٔ Mesa؛ (8) تأیید/رد PR #43.
- تصمیم این آدندوم: **`READY WITH DOCUMENTED LIMITATIONS`** برای CI/MSI و توسعهٔ کنترل‌شدهٔ Otragh؛ **NOT READY** برای بوت خودکار OpenCode بدون دخالت، Production/Release، و ادعای Parity مک. هیچ Merge/Deployment/Publish انجام نشد.
