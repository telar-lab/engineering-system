# زیرساخت توسعه Telar Otragh Lab: Runner 21، OpenCode و زنجیره بازیابی خودکار

**نسخه:** 1.0.0  
**تاریخ شاهد:** 2026-12-24 (UTC)  
**وضعیت:** Operational record — Evidence snapshot; سیاست جدیدی تصویب نمی‌کند و جای Project Profile را نمی‌گیرد.  
**دامنه:** Mac میزبان UTM/تونل، VM کانونیک Ubuntu، OpenCode، سلامت‌سنجی و GitHub Actions Runner 21 در مخزن `telar-lab/otragh`.  
**منابع اصلی:** وضعیت زنده Mac/Ubuntu، فایل‌های سرویس/LaunchAgent، لاگ‌های محلی، GitHub API و اجرای واقعی Workflow؛ جزئیات هویتی/محرمانه (کلید، توکن، URL تونل) عمداً حذف شده است.

---

## ۱. خلاصه معماری

زیرساخت از دو لایه اصلی تشکیل شده است:

1. **Mac میزبان:** macOS 11.7.11 (`Darwin 20.6.0 x86_64`) با UTM 4.7.5. UTM یک VM Ubuntu با QEMU اجرا می‌کند. LaunchAgentهای کاربر `quy` مسئول راه‌اندازی VM کانونیک، تونل معکوس SSH، MCP محلی و چرخش لاگ هستند.
2. **VM کانونیک Ubuntu:** سرویس‌های کاربری (`systemd --user` با `Linger=yes`) شامل OpenCode Supervisor/Server، مانیتور سلامت و سرویس سیستمی GitHub Actions Runner 21. تونل معکوس SSH پورت محلی `18766` روی Ubuntu را به MCP روی Mac (`127.0.0.1:18765`) متصل می‌کند.

```mermaid
flowchart TD
    A[Mac power-on] --> B[macOS boot]
    B --> C{Auto-login enabled?}
    C -- "No — manual GUI login required" --> D[launchd user LaunchAgents]
    D --> E[com.telar.utm-autostart]
    E --> F[UTM 4.7.5 + utmctl: UUID 6C3BA266-006F-4B42-83DC-1971C73E2E60]
    F --> G[QEMU Ubuntu VM: 8 vCPU / 4096 MB / backup-2026-12-20 disk]
    D --> H[com.telar.mac-agent-tunnel]
    H --> I{Ubuntu SSH 192.168.64.2:22 ready?}
    I -- "retry every 5s" --> H
    I -- yes --> J[ssh -R 127.0.0.1:18766:127.0.0.1:18765]
    G --> K[Ubuntu systemd user + system services]
    K --> L[opencode.service -> supervisor -> opencode serve 127.0.0.1:49374]
    K --> M[telar-health.timer -> health monitor]
    G --> N[actions.runner... service -> Runner 21]
    J --> O[Ubuntu 127.0.0.1:18766 -> Mac MCP 127.0.0.1:18765]
    N --> P[GitHub Actions job execution]
```

**نکته کلیدی:** به دلیل فعال نبودن Auto-login در macOS، زنجیره بالا در بوت کامل فقط پس از ورود دستی `quy` به GUI آغاز می‌شود. شواهد لاگ نشان می‌دهد پس از ورود GUI، Auto-start و Tunnel خودکار بالا آمده‌اند؛ اما بوت بدون دخالت دستی (Scenario D) اثبات نشده است.

---

## ۲. ماشین‌ها و ماشین‌های مجازی

### ۲.۱ میزبان Mac

- سیستم‌عامل: macOS 11.7.11 (Build 20G1443)، معماری x86_64.
- کاربر تعاملی: `quy`.
- Auto-login: **غیرفعال**؛ `/etc/kcpassword` وجود ندارد و `autoLoginUser` ثبت نشده است.
- آخرین بوت مشاهده‌شده: 2026-12-24 11:56:53 UTC؛ ورود کنسول `quy` در 15:35 محلی (12:05 UTC)؛ UTM از حدود 15:36 محلی در حال اجرا بود.
- بار مک در زمان ممیزی بالا بود (load average حدود 9 تا 13؛ QEMULauncher حدود 244% CPU) و در بازه‌های قبلی نیز UTM crash/hang و timeout در `utmctl` ثبت شده بود.

### ۲.۲ ماشین‌های مجازی UTM

| Bundle | UUID | وضعیت زنده | نقش/تصمیم |
|---|---|---|---|
| `Telar-Private_CI.utm` | `217E95E3-7544-4407-9429-69FC54703732` | `stopped` | نسخه اصلی قدیمی؛ در مسیر Auto-start نیست |
| `telar-private-ci-backup-2026-12-20.utm` | `6C3BA266-006F-4B42-83DC-1971C73E2E60` | **`started`** | VM کانونیک فعال `Telar-Private_CI` |
| `telar-private-ci-backup-2026-12-17.utm` | `1D196E81-...` | `stopped` | پشتیبان قدیمی |
| `Telar-Private-CI-TSC-Test.utm` | `CEF40C8D-...` | `stopped` | Clone آزمایشی؛ عمداً هرگز شروع نمی‌شود |

- **UUID/Registry:** هر چهار bundle اکنون UUID یکتا و منطبق با Registry دارند (مشکل UUID تکراری checkpoint قبلی در وضعیت زنده رفع شده بود).
- **مسیر واقعی دیسک VM فعال:**
  `/Users/quy/Library/Containers/com.utmapp.UTM/Data/Documents/telar-private-ci-backup-2026-12-20.utm/Data/910302A1-5156-4009-8F3A-A4E8F5FE8038.qcow2`
- **مشخصات QEMU فعال:** `-uuid 6C3BA266-...`، `-cpu Haswell`، ۸ CPU، ۴۰۹۶MB RAM، شبکه Shared.
- **MAC تکراری:** آدرس `FA:7E:15:72:45:93` در سه bundle اصلی، backup-20 و backup-17 تکرار شده است. چون فقط VM کانونیک هم‌زمان اجرا می‌شود تداخل فعلی گزارش نشده؛ تغییر MAC بدون پشتیبان/تصویب انجام نشد.
- **قاعده حفاظتی:** بدون تأیید صریح، هیچ VM/دیسکی حذف یا از scratch ساخته نمی‌شود و Clone (`CEF40C8D`) هرگز اجرا نمی‌شود.

---

## ۳. سرویس‌ها، پورت‌ها و سلامت

### ۳.۱ سرویس‌های Mac

| سرویس/LaunchAgent | مسیر/برنامه | رفتار و پورت | شاهد سلامت/وضعیت 2026-12-24 |
|---|---|---|---|
| `com.telar.mac-agent-mcp` | `/Users/quy/telar-mac-agent/server.js` | Node؛ Listen روی `127.0.0.1:18765`؛ `GET /health` | PID `463`، exit `0`؛ `curl http://127.0.0.1:18765/health` = `200` |
| `com.telar.mac-agent-tunnel` | `/Users/quy/telar-mac-agent/start-reverse-tunnel.sh` | انتظار `nc` برای `192.168.64.2:22` سپس `ssh -N -T -R 127.0.0.1:18766:127.0.0.1:18765 telar-private-ci`؛ `KeepAlive` | PID `3156`؛ `last exit status` در `launchctl` برابر `255` (مربوط به خروج قبلی)؛ health از Ubuntu `200` |
| `com.telar.utm-autostart` | `/Users/quy/telar-mac-agent/start-main-vm.py` | `RunAtLoad`؛ `StartInterval=180`؛ `flock`؛ هدف UUID کانونیک؛ launch مخفی UTM + `utmctl` | PID `3889`، exit `0`؛ لاگ تکرار «Canonical VM already running» |
| `com.telar.log-maintenance` | `/Users/quy/telar-mac-agent/rotate-logs.sh` | `RunAtLoad`؛ `StartInterval=86400` | در `launchctl` لود شده (`- 0`) |

پورت‌های محلی Mac: `127.0.0.1:18765` (MCP). تونل SSH به `192.168.64.2:22` متصل است و `18766` روی loopback Ubuntu را به `18765` Mac نگاشت می‌کند.

### ۳.۲ سرویس‌های Ubuntu

| سرویس/Unit | مدیر | پردازه/پورت | تنظیمات مهم | شاهد 2026-12-24 |
|---|---|---|---|---|
| `opencode.service` | systemd user | Supervisor PID `1477`، OpenCode PID `2880`، `127.0.0.1:49374` | `Restart=always`، `RestartSec=5`، `KillMode=control-group`، `StartLimitIntervalSec=0`، `flock` | active/running؛ `/api/info` = `401` (سالم، نیازمند احراز هویت) |
| `telar-health.timer` / `.service` | systemd user timer | اجرای هر ~۱۲۰ ثانیه، `oneshot` | `OnActiveSec=30s`، `OnUnitActiveSec=120s`، `AccuracySec=10s` | اجراهای خودکار 18:53:33 تا 19:06:34 UTC؛ `NextElapse` معتبر |
| `actions.runner.telar-lab-otragh.telar-private-ci-otragh.service` | systemd system | `/opt/actions-runner/otragh/runsvc.sh`، کاربر `github-runner` | `Restart=always`، `RestartSec=10`، `KillMode=process`؛ تنظیم rootless Docker override موجود اما گروه Docker کاربر فعال نیست | systemd `active`؛ Runner 21 API: `online`، labels `self-hosted, Linux, X64, otragh` |
| SSH (`sshd`) | systemd system | `0.0.0.0:22` / `[::]:22` | ورود تونل با alias `telar-private-ci` | اتصال تونل فعال؛ از Mac `nc 192.168.64.2 22` موفق |
| MySQL/MariaDB (موجود در سیستم) | سرویس سیستم | `3306` / `33060` | خارج از دامنه این Workflow | در تست Runner 21 استفاده نشد |

**سلامت‌سنجی:** `telar-health-monitor.sh` کد `200` و `401` را برای OpenCode سالم می‌داند (401 یعنی سرویس پاسخ می‌دهد ولی توکن/احراز هویت لازم است؛ آن را نباید خطا شمرد). `tunnel_mcp=UP(http=200)` از Ubuntu به `127.0.0.1:18766/health` تأیید شد. OpenCode Supervisor لاگ خود را در `/home/ciadmin/.local/state/opencode/supervisor.log` و مانیتور در `/home/ciadmin/.local/state/telar-infra/health.log` می‌نویسد.

---

## ۴. مسیرها و فایل‌های کلیدی

### ۴.۱ Mac

| مسیر | نقش |
|---|---|
| `/Users/quy/telar-mac-agent/server.js` | سرور MCP و endpoint `/health` روی `127.0.0.1:18765` |
| `/Users/quy/telar-mac-agent/start-reverse-tunnel.sh` | پایدارساز تونل معکوس SSH به Ubuntu |
| `/Users/quy/telar-mac-agent/start-main-vm.py` | Auto-start امن VM کانونیک با قفل و `utmctl` |
| `/Users/quy/telar-mac-agent/rotate-logs.sh` | چرخش لاگ‌ها |
| `/Users/quy/telar-mac-agent/logs/` | `utm-autostart.log`، `tunnel-supervisor.log`، `launchd-*.log` (حاوی جزئیات حساس تونل نباشد) |
| `/Users/quy/Library/LaunchAgents/com.telar.*.plist` | تعریف LaunchAgentهای چهارگانه |
| `/Users/quy/Library/Containers/com.utmapp.UTM/Data/Documents/*.utm/` | Bundleهای UTM و دیسک‌های qcow2 |
| `/Users/quy/projects/engineering-system/` | Clone محلی مستندات (فایل untracked `-name composer.json` دست‌نخورده) |

### ۴.۲ Ubuntu

| مسیر | نقش |
|---|---|
| `/home/ciadmin/.config/systemd/user/opencode.service` | Unit پایدار Supervisor |
| `/home/ciadmin/.local/bin/opencode-supervisor.sh` | Supervisor با `flock`، health check، grace period، recovery و log rotation |
| `/home/ciadmin/.opencode/bin/opencode` | باینری OpenCode (`v2.6.6`)؛ دستور سرویس: `opencode serve --service` |
| `/home/ciadmin/.local/state/opencode/supervisor.log` | لاگ چرخشی Supervisor |
| `/home/ciadmin/.local/state/telar-infra/health.log` | لاگ سلامت دوره‌ای |
| `/home/ciadmin/.config/systemd/user/telar-health.service` و `.timer` | مانیتور سلامت |
| `/home/ciadmin/.local/bin/telar-health-monitor.sh` | منطق مانیتور سلامت |
| `/home/ciadmin/opencode-backups/` | پشتیبان‌های فایل‌های state/unit/script |
| `/opt/actions-runner/otragh/` | نصب Runner 21؛ `_diag/` لاگ‌های تشخیصی |
| `/etc/systemd/system/actions.runner.telar-lab-otragh.telar-private-ci-otragh.service` | Unit سیستمی Runner 21 |
| `/home/ciadmin/otragh-develop/` | Clone مخزن `telar-lab/otragh` |
| `/home/ciadmin/runner21-work/` | Worktree مستقل تست CI روی branch `ci/runner21-e2e-smoke-20261224` |
| `/home/ciadmin/engineering-system-pr/` | Clone جداگانه مخزن `telar-lab/engineering-system` برای PR مستندات |

---

## ۵. زنجیره راه‌اندازی و رفتار خودکار

1. پس از روشن‌شدن Mac، macOS بالا می‌آید. چون Auto-login فعال نیست، ورود دستی `quy` به GUI لازم است.
2. پس از ورود کاربر، `launchd` در دامنه کاربر LaunchAgentها را اجرا می‌کند (`RunAtLoad=true`).
3. `com.telar.utm-autostart` هر ۱۸۰ ثانیه (و در بار اول) با `flock` بررسی می‌کند:
   - UTM را در صورت نیاز از طریق Launch Services اجرا می‌کند؛
   - با `utmctl` فقط UUID `6C3BA266-006F-4B42-83DC-1971C73E2E60` را هدف می‌گیرد؛
   - اگر VM قبلاً `started` باشد، هیچ restart/تغییری انجام نمی‌دهد.
4. هم‌زمان `com.telar.mac-agent-tunnel` تا آماده‌شدن SSH روی `192.168.64.2:22` هر ۵ ثانیه تلاش می‌کند و سپس تونل معکوس را با `ExitOnForwardFailure=yes` و `ServerAliveInterval=30` بالا می‌آورد. `KeepAlive` باعث تلاش مجدد پس از خروج می‌شود.
5. در Ubuntu، به‌دلیل `Linger=yes` کاربر `ciadmin`، سرویس‌های کاربری بدون ورود تعاملی اجرا می‌شوند:
   - `opencode.service` اسکریپت Supervisor را اجرا می‌کند؛ Supervisor با `flock` از اجرای نمونه دوم جلوگیری می‌کند و در صورت خرابی تأییدشده، OpenCode را دوباره راه می‌اندازد؛
   - `telar-health.timer` هر ~۲ دقیقه مانیتور سلامت را اجرا و نتیجه را در `health.log` ثبت می‌کند؛
   - سرویس سیستمی Runner 21 به GitHub وصل می‌شود و برای labelهای `self-hosted, Linux, X64, otragh` منتظر Job می‌ماند.
6. GitHub Actions Workflow روی Runner 21 اجرا می‌شود و در صورت نیاز سرویس‌های محلی (OpenCode و تونل) را از Ubuntu/Health بررسی می‌کند.

**شواهد واقعی بوت/ورود اخیر:** در 2026-12-24 پس از ورود GUI، `utm-autostart` در چند تلاش اول Registry/SSH را آماده دید و در 12:10:47 UTC «Canonical VM started and confirmed» ثبت کرد؛ Tunnel نیز پس از انتظار برای SSH در 12:14:17 UTC تونل را بالا آورد. پس از بوت مجدد VM/Ubuntu در 18:36 UTC نیز Tunnel در 18:38:05 UTC و سرویس‌های Ubuntu بالا آمدند. با این حال این شواهد «بوت کامل بدون لاگین دستی» را اثبات نمی‌کنند.

**مشاهده تکمیلی 19:27–19:29 UTC:** در حالی که VM کانونیک از قبل روشن بود، `utm-autostart` ابتدا UTM را مخفی launch کرد و Registry آماده نشد؛ پس از fallback به فعال‌سازی استاندارد، Registry در 19:29:16 UTC آماده شد. VM restart نشد و `utmctl list` همچنان فقط `6C3BA266-...` را `started` نشان داد. این رفتار نشان می‌دهد آماده‌سازی Registry گاهی کند/نیازمند fallback است و در ارزیابی Scenario D باید لحاظ شود.

---

## ۶. وابستگی‌ها و پیش‌نیازها

- **Mac:** macOS 11.7.11، UTM 4.7.5، `utmctl`، OpenSSH، `nc`، Python 3 برای اسکریپت Auto-start، Node.js برای MCP (نسخه Node مک در ممیزی قبلی `v22.23.3` بود).
- **UTM:** bundle کانونیک `telar-private-ci-backup-2026-12-20.utm` با UUID `6C3BA266-...` و دیسک qcow2 سالم؛ باید در Registry دیده شود.Clone و نسخه‌های قدیمی نباید اجرا شوند.
- **SSH/تونل:** کلید و alias `telar-private-ci` از Mac به Ubuntu؛ بدون چاپ کلید/آدرس محرمانه. SSH Ubuntu روی `22` گوش می‌دهد.
- **Ubuntu:** منابع محدود: ۸ vCPU، حدود `3.3Gi` RAM، دیسک ریشه `37G` (حدود `20-21G` آزاد در زمان تست). PHP `8.5.4` و Composer `2.9.5` موجودند؛ Node/npm سیستم‌عامل موجود نیست و Workflow با `actions/setup-node@v4` نسخه Node 22 را فراهم می‌کند.
- **GitHub Runner 21:** نصب `/opt/actions-runner/otragh`، کاربر `github-runner`، اتصال خروجی به GitHub؛ Runner 22 (`msi-wsl-otragh`) آفلاین است و استفاده نمی‌شود. کاربر Runner عضو گروه Docker نیست؛ Workflow فعلی Docker لازم ندارد.
- **پایداری منابع:** `clocksource` فعلی `tsc-early` است؛ سابقه بار بالا و کار calibration هسته دیده شده. تغییر سطح root انجام نشد و باید در بهره‌برداری روزانه مانیتور شود. تحت فشار CPU، `npm ci` می‌تواند چند دقیقه طول بکشد.

---

## ۷. راهکارهای بازیابی، نگهداری و تست

### ۷.۱ بررسی سریع سلامت (فقط خواندنی)

```bash
# Ubuntu
systemctl --user status opencode.service --no-pager | head -12
curl -sS -o /dev/null -w 'opencode=%{http_code}\n' --max-time 5 http://127.0.0.1:49374/api/info
curl -sS -o /dev/null -w 'tunnel_mcp=%{http_code}\n' --max-time 7 http://127.0.0.1:18766/health
systemctl --user list-timers telar-health.timer --no-pager
tail -n 10 /home/ciadmin/.local/state/telar-infra/health.log
systemctl is-active actions.runner.telar-lab-otragh.telar-private-ci-otragh.service
gh api repos/telar-lab/otragh/actions/runners --jq '.runners[] | "\(.id) \(.name) status=\(.status) busy=\(.busy)"'
```

```bash
# Mac (از طریق MCP run_command یا ترمینال محلی)
launchctl list | grep com.telar
tail -n 15 /Users/quy/telar-mac-agent/logs/utm-autostart.log
tail -n 15 /Users/quy/telar-mac-agent/logs/tunnel-supervisor.log
curl -sS -o /dev/null -w 'mcp_local=%{http_code}\n' --max-time 5 http://127.0.0.1:18765/health
```

### ۷.۲ Supervisor OpenCode

- **اصلاح اعمال‌شده روی دیسک (2026-12-24):**
  - حذف race خواندن دوباره `http_code` در لاگ سلامت (`is_healthy_code "$code"`)؛
  - اصلاح `kill "$signal" "$pid"` به `kill -s "$signal" "$pid"` تا پردازه هنگ‌کرده واقعاً `TERM`/`KILL` شود؛
  - نصب atomic با `mv` روی `/home/ciadmin/.local/bin/opencode-supervisor.sh`؛
  - پشتیبان: `/home/ciadmin/opencode-backups/opencode-supervisor.sh.20261224-190615.bak`.
- **وضعیت پردازه زنده:** Supervisor فعلی PID `1477` (شروع 18:38:03 UTC) هنوز کد قدیمی را از inode قدیمی اجرا می‌کند (`/proc/1477/fd/255 -> ... (deleted)`). هیچ restart سرویسی در این مرحله انجام نشد چون نشست جاری از طریق همان OpenCode فعال است. کد اصلاح‌شده از بوت/ریستارت بعدی VM یا سرویس اجرا می‌شود.
- **تست ایزوله Scenario C:** روی پورت `49375` و state موقت `/tmp/opencode/scenario-c/state` با fake `opencode serve` انجام شد. ابتدا به دلیل باگ `kill` تست شکست خورد (`RECOVERY_OK=0`؛ log در `scenario-c-initial-bug-20261224.log`). پس از اصلاح، پردازه با `SIGSTOP` هنگ شد و Supervisor آن را با `terminating`/`force-terminating` بست، نمونه جدید را بالا آورد و health `401` با PID جدید تأیید شد (`TEST_OK`؛ log در `/home/ciadmin/.local/state/telar-infra/scenario-c-isolated-20261224.log`). نمونه تست پاک‌سازی شد.
- **بازیابی در صورت خرابی واقعی OpenCode:** پس از restart/بوت بعدی، Supervisor اصلاح‌شده باید خودکار عمل کند. تا قبل از restart، در صورت خرابی می‌توان با تأیید صریح و آگاهی از قطع نشست، سرویس را restart کرد؛ این کار در این مرحله انجام نشد.

### ۷.۳ Timer سلامت Ubuntu

- **باگ رفع‌شده:** Timer قبلی با `OnBootSec`/`Persistent` پس از بوت‌های قبلی `NextElapseUSecMonotonic=infinity` داشت و دیگر اجرا نمی‌شد.
- **اصلاح:** `OnActiveSec=30s` + `OnUnitActiveSec=120s` + `AccuracySec=10s`؛ backup در `/home/ciadmin/opencode-backups/telar-health.timer.20261224-185258.bak`.
- **بازگردانی در صورت نیاز:**
  ```bash
  cp -a /home/ciadmin/opencode-backups/telar-health.timer.20261224-185258.bak \
    /home/ciadmin/.config/systemd/user/telar-health.timer
  systemctl --user daemon-reload
  systemctl --user restart telar-health.timer
  ```
- **شاهد موفقیت:** اجراهای خودکار متعدد در `health.log` از 18:53:33 تا 19:06:34 UTC ثبت شد و `NextElapse` در `systemctl --user list-timers` معتبر است.

### ۷.۴ GitHub Actions Runner 21 و Workflow

- Workflow آزمایشی روی branch `ci/runner21-e2e-smoke-20261224` در worktree `/home/ciadmin/runner21-work` اضافه شد. Commit اول: `76c748f952e5f710cd7c193c4a8b625eaa59251e`؛ Commit نهایی: `65bd815c34682848de156b952396659a072483ae`.
- مسیر فایل: `.github/workflows/private-runner-e2e-smoke.yml`؛ Trigger فقط `push` روی همین branch آزمایشی و `workflow_dispatch` است؛ `permissions: contents: read`؛ `runs-on: [self-hosted, Linux, X64, otragh]`؛ `timeout-minutes: 20`.
- مراحل: checkout، setup-node 22، نمایش Runner/tool versions، `npm ci --no-audit --no-fund`، `npm run lint`، اجرای مستقیم unit testهای مخزن با `./node_modules/.bin/tsx --test` روی فایل‌های `src/router.test.ts` و `src/salesQty.test.ts`، `npm run build`، ثبت خروجی `dist`. هیچ deploy/migration یا تغییر Production در آن نیست.
- **Run اول (`51648205372`، commit `76c748f9`)**: مراحل checkout، setup-node، نمایش نسخه‌ها، `npm ci` و `npm run lint` موفق شدند، اما مرحله تست با اجرای `npm test` شکست خورد چون `package.json` روی `origin/main` اسکریپت `test` ندارد (`npm error Missing script: "test"`). این شکست ناشی از فرض نادرست Workflow بود، نه شکست تست‌های خود مخزن. لاگ: `/home/ciadmin/.local/state/telar-infra/ci-run-51648205372-first-failed.log`.
- **Run دوم (`51650333688`، commit `65bd815c`) — موفق:**
  - URL: `https://github.com/telar-lab/otragh/actions/runs/51650333688`؛ `conclusion=success`؛ پایان 19:25:07 UTC؛ مدت Job حدود 14m13s.
  - Runner: `telar-private-ci-otragh`؛ OS: `Linux 7.0.0-48-generic x86_64`؛ User: `github-runner`؛ Node `v22.24.0`؛ npm `10.9.9`؛ PHP `8.5.4`؛ Composer `2.9.5`؛ Git `2.53.0`.
  - نصب: `added 256 packages`؛ Lint (`tsc --noEmit`) موفق؛ Unit tests: فایل‌های `src/router.test.ts` و `src/salesQty.test.ts`، نتیجه `# tests 9`، `# pass 9`، `# fail 0`؛ Build: `vite build` موفق و خروجی `dist/` تولید شد؛ پیام پایانی: `Build completed at 2026-12-24T19:23:54Z` و `Private runner 21 E2E smoke test passed.`
  - هشدار غیرمخرب: در Post step مربوط به `setup-node`، ذخیره cache با خطای `/usr/bin/tar ... file changed as we read it` همراه شد؛ چون نتیجه Job/تست‌ها موفق بود این هشدار فقط بر cache اثر دارد و شکست Workflow محسوب نمی‌شود.
  - شاهدها: metadata در `/home/ciadmin/.local/state/telar-infra/ci-run-51650333688-metadata.json` و لاگ کامل در `/home/ciadmin/.local/state/telar-infra/ci-run-51650333688.log`.
- **عدم تغییر شاخه‌های اصلی:** پس از Run، `main` روی `f5dc318fea84b5a448dd99b1025d8f078aa25cff` و `develop` روی `51f5757580fd51f4747293201d715e00d6fbb3fc` باقی ماندند؛ فقط branch آزمایشی `ci/runner21-e2e-smoke-20261224` تغییر کرد. هیچ merge/deploy انجام نشد.
- برای بررسی مجدد:
  ```bash
  gh run view 51650333688 --repo telar-lab/otragh --json status,conclusion,url,jobs
  gh run view 51650333688 --repo telar-lab/otragh --log
  ```
- **پاک‌سازی بعد از تست:** Workflow و branch آزمایشی نباید روی شاخه‌های اصلی merge شوند؛ پس از پایان تست، branch/workflow موقت باید حذف یا آرشیو شود (در این مرحله همچنان باز است تا شواهد قابل ردیابی باشند).

### ۷.۵ Auto-start و UTM

- Auto-start فقط UUID کانونیک را هدف می‌گیرد؛ در صورت `Canonical VM already running` هیچ کاری انجام نمی‌دهد.
- در صورت hang شدن UTM، عیب‌یابی فقط مشاهده‌ای انجام شود (`utmctl list`، لاگ‌ها، `sample`); کشتن/restart UTM یا VM زنده بدون تأیید صریح ممنوع است، چون نشست و دیسک ممکن است آسیب ببیند.
- راه‌اندازی دستی QEMU با دورزدن UTM توصیه نمی‌شود.

---

## ۸. عیب‌یابی

| نشانه | علت محتمل | اقدام امن |
|---|---|---|
| پس از بوت مک هیچ سرویسی بالا نیامده | Auto-login غیرفعال است؛ سیستم منتظر ورود GUI است | ورود دستی به GUI یا تصویب جداگانه برای Auto-login؛ تا آن زمان Scenario D را BLOCKED ثبت کنید |
| `utmctl` پاسخ نمی‌دهد یا timeout | UTM در حال hang یا Registry آماده نیست؛ سابقه crash/hang و بار بالا | `start-main-vm.py` خودش retry می‌کند؛ لاگ را بررسی کنید؛ پردازه زنده را بدون تأیید نکشید |
| VM کانونیک اجرا نیست | Registry/UUID یا دیسک یا خطای UTM | `utmctl list` و `Config.plist` backup-20 را بررسی کنید؛ Clone را اجرا نکنید؛ در صورت نیاز از پشتیبان/تأیید استفاده کنید |
| `tunnel_mcp` از Ubuntu `000` یا `502` | SSH آماده نیست، تونل قطع شده، یا MCP Mac پاسخ نمی‌دهد | `tunnel-supervisor.log` و `/health` محلی Mac را بررسی کنید؛ `KeepAlive` معمولاً خودش retry می‌کند |
| `launchctl` برای tunnel عدد `255` نشان می‌دهد اما health سالم است | last exit مربوط به خروج قبلی است، نه وضعیت فعلی | به health واقعی و PID نگاه کنید؛ سرویس فعال را بدون نشانه قطعی restart نکنید |
| OpenCode `http=401` | سرویس بالا است ولی احراز هویت لازم دارد | سالم محسوب می‌شود؛ فقط `000`/اتصال ناموفق نشانه خرابی است |
| OpenCode `http=000` یا پردازه هنگ | سرویس/پردازه از کار افتاده؛ تا restart بعدی Supervisor زنده ممکن است باگ kill قدیمی را داشته باشد | لاگ Supervisor را ببینید؛ در صورت نیاز با تأیید، سرویس/VM restart شود |
| Timer سلامت هیچ اجرایی ثبت نمی‌کند | مشکل زمان‌بندی `OnBootSec`/`Persistent` یا توقف user manager | `systemctl --user list-timers telar-health.timer`؛ `NextElapse` و `OnUnitActiveSec` را بررسی کنید؛ طبق بخش ۷.۳ اصلاح کنید |
| Runner 21 آفلاین یا Job در صف | سرویس Runner یا شبکه خروجی یا VM قطع است | `systemctl status actions.runner...`، `_diag/Runner_*.log`، GitHub API runners را بررسی کنید؛ Runner 22 را به کار نگیرید |
| `npm ci` روی Runner کند است | منابع محدود Ubuntu (3.3Gi RAM) و بار همزمان QEMU/OpenCode در میزبان | شکیبایی/بررسی `free -h`، `uptime`، `ps`؛ مصرف CPU را با kill بدون هماهنگی قطع نکنید |
| Job نیاز به Docker دارد | کاربر `github-runner` در گروه Docker نیست | تغییر گروه/root نیازمند تصویب است؛ فعلاً Workflow نباید به Docker وابسته باشد |

---

## ۹. امنیت و کنترل دسترسی

- **عدم ثبت Secret:** هیچ کلید SSH، توکن OpenCode، توکن GitHub، رمز، URL محرمانه تونل یا داده Production در این سند یا repository ثبت نشده است. گزارش‌ها/لاگ‌های خام نیز نباید چنین مقادیری را منتشر کنند.
- **Pinned loopback:** MCP مک روی `127.0.0.1:18765`، OpenCode روی `127.0.0.1:49374` و endpoint تونل روی `127.0.0.1:18766` گوش می‌دهند؛ نباید بدون معماری امنیتی و تصویب روی اینترنت عمومی expose شوند. تونل SSH فقط نگاشت معکوس loopback است.
- **کمترین دسترسی:** Runner 21 با کاربر `github-runner` و بدون گروه Docker/root اجرا می‌شود. Workflow تست فقط `contents: read` دارد و روی branch آزمایشی است. `actions/checkout` به commit pin شده؛ استفاده از `actions/setup-node@v4` باید در بازبینی Workflow نهایی/Pin SHA بررسی شود.
- **کنترل تغییرات:** تغییرات سرویس/ریستارت/root/Auto-login/MAC/دیسک نیازمند تأیید صریح کاربر است. پشتیبان‌گیری قبل از تغییر الزامی است. عملیات Production/Staging/پایگاه داده انجام نشد.
- **Branch/PR:** در GitHub Free خصوصی، حفاظت بومی branch در دسترس نیست؛ کنترل‌های دستی PR/Review/Check طبق اسناد [Branch Protection](../18-branch-protection-and-merge-policy.md) و [Change Control](../19-change-and-evidence-policy.md) اعمال می‌شود. تغییرات این مستند نیز فقط از طریق branch/PR جداگانه و بدون merge مستقیم به `main` ارائه می‌شود.
- **محدودیت‌های مجاز:** Auto-login و SSH/Tunnel/OpenCode active نباید برای تست‌های مخرب قطع شوند؛ هرگونه قطع شبکه/سیستم باید با تأیید و زمان‌بندی امن انجام شود.

---

## ۱۰. تست‌ها و شواهد واقعی (2026-12-24 UTC)

| زمان (UTC) | تست | نتیجه | شاهد |
|---|---|---|---|
| 18:52–19:06 | اصلاح Timer و اجرای خودکار تکراری | PASS | `health.log`؛ اجراهای 18:53:33، 18:55:43، 18:57:54، 19:00:06، 19:02:15، 19:04:25، 19:06:34 |
| 18:49–19:06 | مانیتور سلامت OpenCode/Tunnel/Runner | PASS | `STATUS overall=UP ... opencode=UP(http=401) tunnel_mcp=UP(http=200) runner=UP(state=active,listener=1)` |
| 19:04–19:05 | Scenario C ایزوله (اولین اجرا با کد قدیمی kill) | FAIL (باگ واقعی) | `scenario-c-initial-bug-20261224.log`؛ `RECOVERY_OK=0` |
| 19:04–19:05 | Scenario C ایزوله پس از اصلاح race و kill | PASS | `scenario-c-isolated-20261224.log`؛ old_pid=7026 -> new_pid=7432، health=401 |
| 18:55–19:06 | دسترسی MCP Mac و خواندن وضعیت/لاگ‌ها | PASS | `run_command` موفق؛ MCP local `/health` = 200 |
| 18:56–19:08 | Workflow واقعی Runner 21، Run اول (`51648205372`) | FAIL (پیکربندی Workflow: `npm test` روی main وجود ندارد) | `ci-run-51648205372-first-failed.log`؛ `Missing script: "test"` |
| 19:10–19:25 | Workflow واقعی Runner 21، Run دوم (`51650333688`) | PASS | checkout/setup/versions/install/lint/test/build موفق؛ 9/9 تست pass؛ `Build completed at 2026-12-24T19:23:54Z`؛ `ci-run-51650333688.log` و metadata |
| جاری | سناریو A کامل (زنجیره پس از بوت + دسترسی خارجی/گوشی) | PARTIAL | سرویس‌های محلی/تونل/ Runner سالم؛ اتصال فیزیکی iPhone تست نشده |
| جاری | سناریو B (قطع/وصل واقعی اینترنت) | NOT TESTED / BLOCKED | بدون تأیید و روش امن، قطع شبکه نشست زنده را از بین می‌برد |
| جاری | سناریو D (Restart کامل مک و بازیابی خودکار) | BLOCKED / NOT TESTED | Auto-login وجود ندارد؛ ورود GUI لازم است؛ Restart زنده انجام نشد |
| جاری | اتصال گوشی پس از Restart | NOT TESTED | در این محیط رابط فیزیکی iPhone قابل مشاهده نیست |

**نکته درباره Scenario A/B/C/D:** تعریف کامل سناریوها در مأموریت اصلی `/tmp/opencode/recovered/seq882_0.txt` آمده است. PASS فقط برای چیزهایی ثبت می‌شود که خروجی واقعی دستور/لاگ/API داشته باشند؛ نتیجه‌گیری از گزارش قدیمی یا فرض انجام نمی‌شود.

---

## ۱۱. پشتیبان‌ها و Rollback

| مورد | مسیر پشتیبان | توضیح |
|---|---|---|
| Timer سلامت Ubuntu | `/home/ciadmin/opencode-backups/telar-health.timer.20261224-185258.bak` | بازگردانی با copy و `daemon-reload`/restart |
| Supervisor OpenCode | `/home/ciadmin/opencode-backups/opencode-supervisor.sh.20261224-190615.bak` | نسخه قبل از اصلاح race/kill؛ برای rollback باید atomic replace و restart سرویس در زمان امن انجام شود |
| پیکربندی UTM مک | `/Users/quy/telar-mac-agent/backup-20261224-223029/utm-configs/` | چهار `Config.plist` bundleها با نام تفکیک‌شده |
| LaunchAgentها/اسکریپت‌های مک | `/Users/quy/telar-mac-agent/backup-20261224-223029/launchagents/` و `scripts/` | نسخه‌های قبل از ممیزی؛ شامل `start-main-vm.py`، `rotate-logs.sh`، `start-reverse-tunnel.sh` |
| تنظیمات UTM | `/Users/quy/telar-mac-agent/backup-20261224-223029/UTM-prefs.plist` | خروجی `defaults export com.utmapp.UTM` |
| State قبلی OpenCode/Unit | `/home/ciadmin/opencode-backups/opencode-state-20261222-192710.tgz`، `opencode.service.20261222-201848.bak` | پشتیبان‌های مرحله قبل |

**Rollback تونل/VM/سرویس‌های زنده:** بدون هماهنگی و تأیید انجام نشود؛ هر rollback باید ابتدا نشست/دسترسی جایگزین را تضمین کند. هیچ پایگاه داده یا فایل Production در این تغییرات لمس نشد.

---

## ۱۲. محدودیت‌ها و موارد باز

1. **Auto-login مک فعال نیست**؛ بوت کاملاً خودکار بدون ورود GUI (Scenario D) نیازمند تغییر حساس/root و تصویب صریح کاربر است. تا آن زمان زنجیره پس از ورود GUI کار می‌کند، نه از لحظه روشن‌شدن مک.
2. **Supervisor زنده هنوز کد قدیمی را در حافظه دارد**؛ اصلاح روی دیسک از بوت/ریستارت بعدی مؤثر است. تا آن زمان احتمال لاگ اشتباه `http=401` یا عدم kill پردازه کاملاً هنگ در پردازه فعلی وجود دارد؛ به همین دلیل restart سرویس/VM در این مرحله انجام نشد.
3. **Workflow آزمایشی** در Run دوم موفق شد اما cache ذخیره‌نشد (هشدار non-fatal `tar` در Post step)؛ نتیجه تست/لینت/بیلد معتبر و موفق است.
4. **Scenario B (قطع/وصل اینترنت)** و **Scenario D (Restart کامل مک)** تست نشده‌اند و نیازمند تأیید/زمان‌بندی امن هستند.
5. **اتصال گوشی iPhone** فقط از طریق backend/tunnel قابل تأیید است؛ تأیید فیزیکی اپلیکیشن گوشی در این محیط ممکن نیست.
6. **Docker برای Runner 21** در دسترس نیست (کاربر `github-runner` در گروه Docker نیست). در صورت نیاز آینده به Docker، تغییر سطح root/گروه نیازمند تصویب است.
7. **MAC تکراری `FA:7E:15:72:45:93`** بین سه bundle باقی است؛ فقط VM کانونیک اجرا می‌شود. همچنین در مشاهده 19:27–19:29 UTC، آماده‌سازی Registry در launch مخفی ناموفق بود و با fallback به Launch Services استاندارد انجام شد؛ هرگونه تغییر MAC/UUID یا تنظیم UTM باید با پشتیبان و تصویب انجام شود.
8. **منابع محدود و `clocksource=tsc-early`** می‌تواند باعث بار بالا/کندی CI شود؛ مانیتورینگ ادامه دارد و تغییر سطح root انجام نشد.
9. **Workflow آزمایشی** نتیجه موفق دارد اما هنوز merge/پاک‌سازی branch انجام نشده است؛ هیچ merge به `main`/`develop` یا تغییر Production انجام نشد و نباید بدون تأیید انجام شود.
10. **مستندات در engineering-system** باید از طریق branch/PR جداگانه (بدون merge مستقیم به `main`) ثبت و لینک PR در گزارش نهایی ثبت شود؛ نسخه قابل انتقال نیز در workspace نگه داشته می‌شود.

---

## ۱۳. تحویل قابل انتقال و مراحل بعدی

- نسخه قابل انتقال این سند: `/home/ciadmin/telar-otragh-lab-infrastructure-2026-12-24.md`
- نقطه بازیابی تفصیلی: `/home/ciadmin/infrastructure-recovery-checkpoint-2026-12-24.md`
- Branch مستندات: `docs/otragh-development-infrastructure-2026-12-24` در `/home/ciadmin/engineering-system-pr` (PR پس از commit/push ثبت می‌شود؛ `main` merge نمی‌شود).
- مراحل بعدی:
  1. ثبت PR مستندات و بازبینی Documentation Quality (Run موفق CI در `51650333688` قبلاً ثبت شده است)؛
  2. دریافت تصمیم صریح برای Auto-login/سناریوی D و روش امن تست قطع/وصل شبکه (Scenario B) و تست گوشی؛
  3. در اولین پنجره امن (تصویب‌شده)، اعمال کد جدید Supervisor با restart سرویس/VM و تأیید بازیابی؛
  4. پاک‌سازی branch/workflow آزمایشی پس از ثبت شواهد، بدون merge به شاخه‌های اصلی.

## ۱۴. مراجع داخلی

- [Project Engineering Profile — Otragh](../projects/otragh.md)
- [Change Control and Evidence Policy](../19-change-and-evidence-policy.md)
- [Branch Protection and Merge Policy](../18-branch-protection-and-merge-policy.md)
- [GitHub Usage and CI Budget Control](../30-github-usage-and-ci-cost-control.md)
- [Engineering Event Log](../21-engineering-event-log.md)

---

## ۱۵. پیوست ممیزی زنده و تطبیق وضعیت (2026-12-24، 20:00–20:08 UTC)

**زمان ممیزی:** 2026-12-24 حدود `20:00:28 UTC` برای Mac (از طریق MCP) و `19:59:27–20:08 UTC` برای Ubuntu/GitHub.
**وضعیت این پیوست:** Evidence snapshot افزودنی؛ بخش‌های قبلی سند حذف یا بازنویسی نشده‌اند و هرجا تعارض وجود دارد، شاهد زنده/جدیدتر این پیوست ملاک است. هیچ سرویس، Runner، تونل، VM یا OpenCode در این ممیزی restart/تغییر داده نشد و هیچ Secret ثبت نشد.

### ۱۵.۱ وضعیت زنده Mac و Ubuntu

| مورد | شاهد زنده | وضعیت |
|---|---|---|
| Mac | macOS `11.7.11` (Build `20G1443`)، `Darwin 20.6.0 x86_64`، `MacBookPro11,2`، ۸ هسته، `16 GiB` RAM، uptime `8:04`، load `7.57 10.01 11.20`، Data volume `64Gi` آزاد (مصرف `69%`) | PARTIAL — میزبان در دسترس و سالم؛ بار بالا و Auto-login غیرفعال |
| Auto-login مک | `/etc/kcpassword` وجود ندارد و `autoLoginUser` ثبت نشده؛ فقط ۴ bundle در UTM | غیرفعال؛ Scenario D همچنان BLOCKED |
| LaunchAgentهای مک | MCP PID `463` exit `0`؛ Tunnel PID `3156` (last exit قدیمی `255`)؛ `utm-autostart` و `log-maintenance` لودشده؛ MCP local health=`200` | سرویس‌ها در عمل فعال/سالم |
| ابزارهای مک | Node `v22.23.3`، npm `10.9.9`، git `2.33.0`، Python `3.8.9`؛ PHP موجود؛ `composer`، `docker` و `mysql` یافت نشدند | ابزارهای اصلی Node/git/Python موجود؛ Composer/Docker/MySQL روی مک یافت نشد |
| UTM مک | در لاگ `19:58:53–19:59:19 UTC`: launch مخفی → registry initialized → «Canonical VM already running»؛ یک fallback امن دیگر نیز در `19:55:51 UTC` ثبت شد؛ هیچ VM restart نشد | VM کانونیک بدون تغییر؛ Registry گاهی کند/fallback |
| Ubuntu | `telar-private-ci`، Ubuntu `26.04.1 LTS`، Linux `7.0.0-48-generic x86_64`، load `5.93 6.32 5.82`، RAM کل `3392Mi` / available `1369Mi`، `/` `21G` آزاد (مصرف `42%`)، clocksource=`tsc-early` (موجود: `tsc-early hpet acpi_pm`) | سالم؛ فشار منابع/بار نیازمند پایش |
| OpenCode | `opencode.service` و Runner systemd `active`؛ Supervisor PID `1477` (inode قدیمی deleted)؛ OpenCode PID `12468`؛ `/api/info=401`؛ `tunnel_mcp=200`؛ health log تا `20:07:14 UTC` شامل `overall=UP` | سالم؛ Supervisor زنده هنوز کد قدیمی را اجرا می‌کند |
| Rootless Docker/MySQL | پردازه‌های `rootlesskit`، `dockerd`، `containerd`، `containerd-shim` و دو `mysqld` زیر UID `1001` (`github-runner`) فعال‌اند؛ `/run/user/1001` متعلق به `github-runner` با mode `0700`؛ `/etc/otragh-ci` همچنان `root:github-runner` با mode `0750` | Rootless Docker تأیید شد؛ دسترسی Rootful Docker/گروه Docker داده نشد و `/etc/otragh-ci` تغییری نکرد |

**تطبیق با متن قبلی:**

- ادعای قبلی «Docker برای Runner 21 در دسترس نیست» فقط نبود عضویت در گروه Rootful/Docker را نشان می‌داد؛ شاهد جدید `19:59–20:07 UTC` وجود Rootless Docker فعال روی UID `1001` را ثابت می‌کند. این یافته عضویت گروه Docker، sudo یا تغییر Rootless→Rootful را مجاز نمی‌کند و مرز `/etc/otragh-ci` دست‌نخورده است.
- `PID`های OpenCode/Supervisor و بازه‌های `health.log` در بخش‌های قبلی متعلق به Snapshotهای قبل‌ترند (OpenCode قبلی PID `2880`؛ فعلی PID `12468`). اصلاح روی دیسک Supervisor همچنان از restart/بوت بعدی فعال می‌شود و سرویس زنده restart نشد.

### ۱۵.۲ وضعیت Runnerها و مخازن (GitHub API، 20:00–20:08 UTC)

| مخزن | Runner / ID | وضعیت زنده | Labels | یادداشت |
|---|---|---|---|---|
| `telar-lab/otragh` | `telar-private-ci-otragh` / `21` | `online`، `busy=true` | `self-hosted,Linux,X64,otragh` | در حال اجرای Run فعال `51654046064`؛ Workflow آزمایشی Smoke Run `51650333688` قبلاً `success` بود |
| `telar-lab/otragh` | `msi-wsl-otragh` / `22` | `offline`، `busy=false` | `self-hosted,Linux,X64,otragh,telar-msi,linux-ci,msi` | شاهد زنده دسترسی MSI نیست؛ ظرفیت MSI `NOT VERIFIED` |
| `telar-lab/engineering-system` | `msi-wsl-engineering-system` / `21` | `offline`، `busy=false` | `self-hosted,Linux,X64,linux-ci,msi,engineering-system` | تنها Runner این مخزن آفلاین است؛ مسیر PR `#44`/`#45` عملاً قابل اجرا نیست |
| `telar-lab/hossein-mahdavi-services` | `msi-wsl-hossein-mahdavi-services` / `21`؛ `telar-private-ci-dama` / `22` | `offline`؛ `online/busy=false` | `...hossein-mahdavi-services...` | مخزن public است؛ Runnerها repository-scoped هستند |
| `telar-lab/sania-elevator-platform` | `msi-wsl-sania-elevator-platform` / `2` | `offline` | `...sania-elevator-platform` | خارج از دامنه تغییر این مأموریت |

- Runnerهای Otragh و engineering-system همچنان مستقل و repository-scoped هستند؛ هیچ Runner جدید ثبت، حذف، relabel یا به مخزن دیگری متصل نشد. Runner 21 تنها روی Otragh فعال است و MSI/سایر Runnerها آفلاین‌اند.
- Run فعال `51654046064` مربوط به branch محصولی `fix/27-admin-order-customer-identity-20261224` (SHA `51f5757580fd51f4747293201d715e00d6fbb3fc`) در زمان ممیزی `in_progress` بود؛ این Run محصولی است و موفقیت Smoke یا آن، اثبات Active-Active کامل یا آمادگی Release نیست.
- `otragh/main` همچنان `f5dc318fea84b5a448dd99b1025d8f078aa25cff` و `otragh/develop` همچنان `51f5757580fd51f4747293201d715e00d6fbb3fc` است. هیچ branch، PR یا Issue محصولی توسط این ممیزی تغییر نکرد.

### ۱۵.۳ تطبیق تناقض‌های مستندات و PRها

| مورد | وضعیت مشاهده‌شده | اقدام/نتیجه ممیزی |
|---|---|---|
| PR `#48` (همین سند) | `OPEN`، head `f3755d67ac13ae3b7bc92945d6cd4bdb1ebbbb09`، بدون Review/Comment؛ Runهای `51652807127` و `51653239294` پیش از شروع Job به‌دلیل Billing حساب GitHub با `runner_id=0` شکست خوردند؛ اعتبارسنجی محلی ۸۴ فایل Markdown را PASS کرد | محتوای سند خطای CI نبود؛ نیازمند رفع Billing یا اجرای Runner داخلی با تصویب است |
| PR `#45` | `OPEN`، head `8617583256a263c4cc85651d7003f5a8689fed0b`؛ Runهای `51609451225` و `51609451207` در صف‌اند چون Runner `engineering-system` آفلاین است | تناقض داخلی اسناد PR `#45` (Mac `NOT VERIFIED` در بخش‌های DWS در برابر شواهد جزئی §23 runbook؛ Snapshot قدیمی Runnerها با تاریخ 2026-12-23 که MSI را online و Mac را offline نشان می‌دهد) باید در همان PR با Addendum تاریخ‌دار تطبیق شود؛ این سند آن را بازنویسی نمی‌کند و Draft/Proposed سیاست محسوب نمی‌شود |
| PR `#44` | `OPEN`، فقط diff مسیر Job به `self-hosted/linux-ci/engineering-system`؛ `mergeStateStatus=CLEAN` ظاهری، اما هیچ Runner آنلاینی برای `engineering-system` وجود ندارد | مسیر فعلی قابل اجرا نیست؛ ادغام پیشنهاد نمی‌شود تا Runner یا تصمیم مالک روشن شود |
| PRهای `#43`، `#42`، `#41`، `#39`، `#46` | به‌ترتیب Draft/`UNSTABLE`، Draft/`DIRTY`، `UNSTABLE`، Draft/`UNSTABLE`، Draft/`UNSTABLE` | سیاست تصویب‌شده نیستند؛ تغییر یا ادغام نشدند |
| مستندات `otragh/main` | `SELF_HOSTED_CI_RUNNER_FA.md` هنوز `Last verified: 2026-12-19` و `clocksource=acpi_pm` را نشان می‌دهد؛ `PRIVATE_CI_MYSQL_SETUP_FA.md` مسیر فایل رمز قدیمی را توضیح می‌دهد | شاهد زنده `tsc-early` با `hpet/tsc-early` موجود است و Issue `#286` شواهد HPET/`tsc-early` را دارد؛ Issue `#292` شواهد `auth_socket`/socket/Laravel را ثبت کرده اما حذف فایل/حساب رمز قدیمی تصویب نشده و مرز `/etc/otragh-ci` تغییری نکرده است. مستندات `main` در این مأموریت ویرایش نشدند |
| Workflowهای Otragh | `develop` شامل تغییرات PR `#298` (merge شده) با Runner Active-Active و `backend-quality.yml` فقط `push` روی branchهای trusted؛ `main` هنوز Workflowهای قدیمی‌تر دارد؛ PR `#301` (Draft) محدودسازی trusted-ref برای Secret-bearingها هنوز merge نشده است | روی `develop`، self-hosted quality فقط `push` است و PR event روی Runner پایدار اجرا نمی‌شود؛ `main` و PR محصولی دست‌نخورده‌اند. PR `#301` و بازبینی نهایی trusted-ref همچنان باز است |
| مخزن public `hossein-mahdavi-services` | `main` در `docs-quality.yml` هنوز `pull_request` را به Runner self-hosted (`telar-private-ci-dama` ID `22`، آنلاین) مسیر می‌دهد؛ PR `#69` (Draft، head `f4bfca8910f80cd43cd239d29d78eba61601174a`) مسیر Fork را به `ubuntu-24.04` جدا می‌کند اما merge نشده؛ Run exact-head Docs Quality `51649693681` Success بوده است | **ریسک امنیتی باز:** تا ادغام/تصویب PR `#69` یا جداسازی رسمی، PRهای Fork عمومی نباید روی Runner پایدار اجرا شوند؛ هیچ Fork نامعتبر اجرا نشد و این مأموریت تغییری در آن مخزن نداد |
| Task Lease | ابزار معتبر و تصویب‌شده‌ای روی `main` وجود ندارد؛ PR `#45` حاوی ابزار پیشنهادی و merge نشده است؛ ref تاریخی `task-leases/engineering-system--mission-smoke-2026-12-23` یک رکورد Smoke آزادشده است | Task Lease برای این مأموریت استفاده نشد و سیاست جدیدی تصویب نشد |
| Notion | در این محیط هیچ ابزار/اتصال Notion پیکربندی نشده است | خواندن/نوشتن Notion انجام نشد؛ محتوای آماده Paste و نام صفحات هدف در `/home/ciadmin/notion-updates-2026-12-24.md` ثبت شده و در گزارش نهایی تحویل می‌شود؛ ادعای به‌روزرسانی Notion نمی‌شود |

### ۱۵.۴ وضعیت Issues باز Otragh و شواهد وابسته

- `#286` (`OPEN`): شواهد HPET/`tsc-early`، ClockSource و Rootless Run `51594451736` ثبت شده؛ معیارهای باز شامل مشاهده پایداری/Idle پس از HPET و Baseline پس از Job برای Listener است. تغییر clocksource/root انجام نشد.
- `#292` (`OPEN`): شواهد `auth_socket` فعال، سوکت `github-runner` و اثبات Laravel ثبت شده؛ مهاجرت PHP 8.4/runtime و حذف فایل رمز/حساب قدیمی تصویب نشده است. `/etc/otragh-ci` دست‌نخورده و هیچ رمزی خوانده/چاپ نشد.
- `#295` (`OPEN`): شواهد اجراهای Composer/Advisory و تست‌های MSI ثبت شده، اما رفع کامل lockfile/advisoryها و Runهای در صف باقی است.
- `#277` (`OPEN`): تشخیص Billing/تخصیص Runner ثبت شده؛ هیچ تغییر Billing/Spending انجام نشد.
- Issueها بسته، ادغام یا Labelگذاری نشدند و شواهد جدیدتر فقط از طریق Commentهای موجود/گزارش نهایی قابل پیگیری است.

### ۱۵.۵ جمع‌بندی پذیرش این ممیزی

| حوزه | نتیجه |
|---|---|
| زیرساخت زنده Mac/Ubuntu/OpenCode/Tunnel/Runner 21 | PASS برای سلامت پایه؛ PARTIAL برای پایداری/Registry/Scenario A |
| Rootless Docker و مرز امنیتی | PASS برای مشاهده Rootless فعال؛ Rootful/گروه Docker/sudo ممنوع و دست‌نخورده |
| Active-Active کامل Mac+MSI | PARTIAL / NOT VERIFIED — Runner 21 Mac فعال است، Runner MSI آفلاین و دسترسی زنده MSI وجود ندارد |
| CI مستندات engineering-system | BLOCKED — Billing/`runner_id=0` و نبود Runner آنلاین `engineering-system` |
| Scenario C ایزوله | PASS (پس از رفع باگ kill/race)؛ Supervisor زنده تا restart بعدی کد قدیمی دارد |
| Scenario B و D و تست فیزیکی iPhone | BLOCKED / NOT TESTED — نیازمند تصویب و زمان‌بندی امن |
| Notion | BLOCKED (عدم وجود اتصال)؛ محتوای آماده Paste تحویل شده است |
| امنیت مخزن public | ریسک باز در `hossein-mahdavi-services` تا تعیین تکلیف PR `#69`؛ Otragh `develop` از PR event روی self-hosted جدا شده است |

### ۱۵.۶ به‌روزرسانی نتیجه CI مستندات (2026-12-24، 20:12 UTC)

- پس از Push commit `009a22d9942404df195ba11ab49a58b2d9bfcbda`، Run جدید `51659207127` در `20:11:35 UTC` ایجاد و در `20:11:47 UTC` با **`conclusion=success`** پایان یافت؛ URL: `https://github.com/telar-lab/engineering-system/actions/runs/51659207127`.
- Job `159684009904` با نام `Validate documentation` روی `ubuntu-latest` (`runner_id=1000003139`) اجرا شد؛ مراحل Checkout، `python3 scripts/validate_docs.py` و Post Checkout موفق بودند. خروجی اعتبارسنجی در لاگ: `Validated 84 Markdown files: local links and whitespace checks passed.` (Commit Merge در Checkout: `456e8c55d9ea14b841293a7116918e47b262de91`).
- در `20:12:54 UTC`، `mergeStateStatus` PR `#48` برابر `CLEAN` و `state=OPEN` بود؛ این سند همچنان بدون Review/Comment و بدون Merge است. Runهای قبلی `51652807127`/`51653239294` (headهای قبلی) به‌دلیل Billing/`runner_id=0` پیش از Job شکست خورده بودند؛ موفقیت Run جدید نشان می‌دهد آن خطای Billing در این لحظه مانع اجرای Checkout/اعتبارسنجی روی `ubuntu-latest` نیست.
- هشدار غیرمخرب لاگ: `Node.js 20 is deprecated` برای `actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683`؛ بر نتیجه Job اثری نداشت.
