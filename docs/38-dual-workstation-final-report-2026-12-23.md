# گزارش نهایی استاندارد مهندسی دو ایستگاه کاری — 2026-12-23

**نظام:** Telar Otragh Lab Engineering System — **استاندارد مهندسی دو ایستگاه کاری (Dual Workstation Engineering Standard)**
**شاخه:** `feat/dual-workstation-engineering-standard-2026-12-23` (بر پایهٔ `main` در `67de0bb7092fce824727f2dee9162d0d59aedb22`)
**Pull Request:** [#45](https://github.com/telar-lab/engineering-system/pull/45) — شاخهٔ `feat/dual-workstation-engineering-standard-2026-12-23`؛ کامیت شواهد پیاده‌سازی `816f095ad9ea0c9c56e7e752d5927cb8db6342bf` (این گزارش در کامیت مستنداتی بعدی تکمیل شد و Runهای همان Head نهایی در کامنت PR ثبت شده‌اند)
**زمان تهیه:** 2026-12-23 (وقت محلی MSI، UTC+03:30) — اسنپ‌شات GitHub/رانرها: 12:53؛ بررسی زندهٔ OpenCode: 13:02
**وضعیت کلی:** **PARTIAL — منتظر تأیید/فعال‌سازی مالک، ادغام PR، و شواهد Mac/اینترنت/دستگاه؛ هیچ مورد نامعلومی PASS گزارش نشده است.**

> این گزارش هیچ توکن، رمز، لینک Pairing، QR، کلید خصوصی، آدرس تونل یا داده مشتری ندارد. هیچ Merge، Approval، Close، Deployment، تغییر Production/Staging، پرداخت/SMS واقعی، Reboot/Logoff، چرخش/حذف Credential، Docker Prune/Volume/Image Delete، حذف Backup، اقدام روی Mac، تونل/پورت/فایروال جدید یا Reset Pairing/QR انجام نشد.

## A. خلاصه اجرایی (Executive Summary)

استاندارد دو ایستگاه کاری طراحی، مستند و با کد و تست پیاده‌سازی شد تا MSI (WSL2) و Mac (UTM) به‌عنوان یک نظام مهندسی Telar Otragh Lab عمل کنند: مسیر مشترک Toolchain، مسیریابی CI خودمیزبان بر پایهٔ Capability، هماهنگی اتمیک Task Lease، تداوم Handoff و Onboarding پروژه‌های آینده.

- **مبانی پذیرفته‌شده در این شاخه (Mode A):** 20 تست خودکار محلی (Task Lease race/fencing/expiry/audit، مسیریابی Capability و رد Labelهای ممنوع، Bootstrap/چک Toolchain، Onboarding و Fixture پروژهٔ آینده) در WSL2 موفق شدند؛ Validator مستندات و Onboarding نیز موفق بودند. جزئیات در بخش K.
- **CI خودمیزبان GitHub روی MSI (Mode B):** در این شاخه `docs-quality.yml` از `ubuntu-latest` به `[self-hosted, linux-ci, engineering-system]` منتقل شد و Workflow پذیرش `dual-workstation-standard.yml` اضافه شد. هر دو Workflow روی رانر `msi-wsl-engineering-system` و روی کامیت `816f095ad9ea0c9c56e7e752d5927cb8db6342bf` با موفقیت اجرا شدند (Runهای `51299870860` و `51299871148`؛ جزئیات در K.2).
- **Mac/UTM:** فقط Runbook 22 بخشی مستند شد؛ Mac متصل، نصب یا تغییر داده نشد. Hardware/CPU/AVX/RAM/Storage، UTM، Issue #286، Toolchain و Parity: **NOT VERIFIED**.
- **Task Lease:** پیاده‌سازی `scripts/task_lease.py` با Refهای Git و Compare-and-Swap اتمیک؛ اثبات Race دو پروسه مستقل با «دقیقاً یک برنده» محلی موفق. آزمون زنده روی Remote واقعی GitHub نیز موفق بود: Claim ← Heartbeat ← Release روی سه Commit الحاقی (بخش E و K).
- **نام‌گذاری رسمی:** `Telar Otragh Lab` و `Otragh` در اسناد فعال استاندارد شد؛ Dama در PR #62 (کامیت `a099574...`) و گزارش/Runbook قبلی Engineering System در کامیت `a1b679a...` اصلاح شد. هویت‌های مخزن مانند `telar-lab/otragh` و تاریخچهٔ Git تغییر نکردند.
- **iPhone:** فقط «Server Running» با شاهد محلی PASS است؛ «Network Reachable»، «Authentication Successful» و «iPhone Connection Verified» همگی **NOT VERIFIED** هستند.
- **بحرانی‌ترین شکاف‌ها:** تأیید/فعال‌سازی مالک، وضعیت Billing/CI میزبان‌شده، Mac/UTM/Issue #286، Docker daemon برای کاربر CI، MySQL، Playwright، مهاجرت Workflowهای Otragh/Dama و اثبات Cold Boot برای OpenCode.

## B. دامنه، اختیارات و محدودیت‌ها

- مأموریت بر پایهٔ دستور مالک در 2026-12-23 برای طراحی، ثبت و پیاده‌سازی استاندارد دو ایستگاه کاری انجام شد.
- محاسبات مهندسی فقط روی سخت‌افزار شرکتی (MSI یا Mac) مجاز است؛ GitHub-hosted runner، Agent ابری، Build ابری، Runner پولی، سرویس پولی و Fallback خودکار به ابر ممنوع است. Jobهای بدون Runner آنلاین در صف می‌مانند.
- Mac در این مأموریت نه متصل شد، نه فرمانی روی آن اجرا شد، نه نصب/تغییر تنظیمات انجام شد؛ فقط مستند Runbook به‌روزرسانی شد.
- کارهای انجام‌شده: شاخه و PR جدید فقط برای مستندات/اسکریپت/تست/Workflow/Manifest؛ هیچ Push مستقیم به شاخهٔ پیش‌فرض، هیچ Merge/Approve/Close، هیچ Close Issue، هیچ Deployment، هیچ تغییر Production/Staging، هیچ پرداخت/SMS واقعی، هیچ Reboot/Logoff، هیچ چرخش/حذف Credential، هیچ Prune/Volume/Image Delete، هیچ حذف Backup، هیچ تونل/پورت/فایروال جدید، هیچ Reset Pairing/QR و هیچ تغییر Mac انجام نشد.
- OpenCode زنده (PID 9628، `127.0.0.1:28894`) حفظ شد؛ سرویس ری‌استارت یا Pairing تغییر نکرد.
- هیچ تست/Quality Gate/Audit/Security Gate حذف، ضعیف یا Skip نشد.

## C. معماری Dual Workstation

| مؤلفه | MSI (WSL2) | Mac (UTM) |
| --- | --- | --- |
| نقش | میزبان اصلی تأییدشدهٔ CI خودمیزبان؛ 4 رانر repo-scoped آنلاین/Idle در اسنپ‌شات | میزبان دوم برای Failover/Parity؛ **فقط مستند — NOT VERIFIED** |
| سیستم | Windows 10 Enterprise 22H2 / Ubuntu 26.04.1 LTS / kernel `6.18.58.1-microsoft-standard-WSL2` / `x86_64` | macOS/UTM/Ubuntu/Arch: **نامعلوم** |
| منابع | 6 vCPU، 3878 MB RAM، HDD مکانیکی؛ یک Heavy Job هم‌زمان | RAM/CPU/AVX/Storage/Arch: باید توسط اپراتور حاضر در Mac ثبت شود |
| رانرها | `msi-wsl-engineering-system`, `msi-wsl-otragh`, `msi-wsl-hossein-mahdavi-services`, `msi-wsl-sania-elevator-platform` (همه online/idle) | رانر قدیمی `telar-private-ci-otragh` offline؛ رانر جدید باید با Token تازه و مستقل ثبت شود |
| محدودیت‌ها | Docker socket برای `ciadmin` رد شد؛ MySQL بومی و Playwright مرورگر نصب نیست | Issue #286 (UTM/QEMU clocksource) باز؛ هیچ دسترسی/نصبی انجام نشد |

- مسیر مشترک Workflow: `runs-on: [self-hosted, linux-ci, <repository-name>]`.
- Labelهای دستگاه (`msi`, `telar-msi`, `mac`) فقط اطلاعاتی روی رانر هستند و در `runs-on` مشترک ممنوع‌اند. Labelهای میزبان‌شده (`ubuntu-*`, `windows-*`, `macos-*`) ممنوع‌اند.
- رانرها Repository-scoped هستند؛ کپی `.credentials`، `.credentials_rsaparams`، `.runner` یا پوشهٔ `_work` بین دستگاه‌ها ممنوع است.
- در نبود رانر واجد شرایط، Job در صف می‌ماند؛ افزودن Fallback میزبان‌شده برای خالی‌کردن صف ممنوع است.

## D. استانداردها، ADR و ثبت سیاست

اسناد جدید/به‌روزرسانی‌شده در `telar-lab/engineering-system`:

- `docs/adr/ADR-0001-dual-workstation-engineering-standard.md` — تصمیم معماری و گزینه‌های جایگزین.
- `docs/31-dual-workstation-engineering-standard.md` — استاندارد مرکزی DWS-001.
- `docs/32-task-lease-standard.md` — استاندارد Task Lease (DWS-002).
- `docs/33-shared-toolchain-and-bootstrap.md` — Toolchain مشترک (DWS-003).
- `docs/34-capability-self-hosted-ci.md` — CI خودمیزبان مبتنی بر Capability (DWS-004).
- `docs/35-project-handoff-and-onboarding.md` — Handoff و Onboarding (DWS-005).
- `docs/36-dual-workstation-acceptance-test-plan.md` — طرح پذیرش A/B/C/D (DWS-006).
- `docs/adoption/2026-12-23-dual-workstation-baseline-audit.md` — ممیزی Baseline.
- `docs/mac-utm-self-hosted-runner-runbook-2026-12-23.md` — Runbook 22 بخشی Mac/UTM (فقط مستند).
- `docs/handoffs/otragh-handoff-2026-12-23.md` — Handoff محصول Otragh.
- `docs/38-dual-workstation-final-report-2026-12-23.md` — همین گزارش.
- `skills/dual-workstation-coordination/SKILL.md` — Skill هماهنگی دو ایستگاه.
- `scripts/task_lease.py`, `scripts/evaluate_runner_capabilities.py`, `scripts/toolchain_check.py`, `scripts/validate_project_onboarding.py` و تست‌های `tests/`.
- `toolchain/manifest.json`, `fixtures/runners/inventory-2026-12-23.json`, `project-onboarding/`, `templates/workflows/`.

ثبت سیاست: در `docs/15-policy-register.md` یک بخش «Proposed policy addenda — pending owner approval» برای POL-20 / DWS Standard اضافه شده است. تا زمان تصمیم و تأیید مالک، این استاندارد **Proposed** است و سیاست‌های Accepted قبلی به قوت خود باقی‌اند.

## E. Task Lease — هماهنگی اتمیک

- هر Task Lease روی Ref مستقل `refs/heads/task-leases/<task-key>` با Commits فقط الحاقی و فایل `lease.json` ذخیره می‌شود.
- Claim با `git push --force-with-lease=<ref>:<expected-parent>` (مقدار خالی برای ایجاد Ref جدید) انجام می‌شود؛ سرور Git فقط یک به‌روزرسانی Ref را می‌پذیرد، پس در Race دو پروسه دقیقاً یک برنده دارد و دیگری Exit Code `10` می‌گیرد.
- توکن Fencing تصادفی 256-bit است؛ فقط `SHA-256` آن در Commit ذخیره و خود توکن یک‌بار در خروجی Claim یا فایل `0600` بیرون از Git نگهداری می‌شود. `status` هرگز `token_hash` را برنمی‌گرداند.
- Heartbeat با توکن معتبر TTL را افزایش می‌دهد؛ Release وضعیت را `released` می‌کند؛ توکن اشتباه/قدیمی/منقضی برای Heartbeat/Release رد می‌شود (Exit `10`).
- پس از انقضا، Claim جدید با `lease_generation` بیشتر و ثبت `previous_holder` جایگزین می‌شود و توکن دارندهٔ قبلی Fence می‌شود.
- هر Transition پذیرفته‌شده یک Commit در تاریخچهٔ Ref است؛ عملیات ردشده Commitی نمی‌سازد. Exit Codeها: `0` موفق، `2` ورودی نامعتبر، `3` خطای انتقال Git، `10` تعارض/Fencing.
- سازگاری با Rate Limit: هر عملیات فقط تعداد محدودی عملیات پروتکل Git (`ls-remote`, `fetch`, `push`) انجام می‌دهد؛ نه REST Polling، نه سرویس ابری، نه محاسبات خارجی.
- اثبات محلی: `tests/test_task_lease.py` با Remote Bare محلی و دو پروسهٔ مستقل از طریق Start Barrier: دقیقاً یک برنده، Heartbeat/Release، توکن اشتباه، Release پس از انقضا، Takeover و تاریخچهٔ 5 Commit؛ همه در WSL2 موفق (بخش K).
- آزمون زنده روی GitHub در 2026-12-23 ساعت 09:38 UTC: برای `task-key=engineering-system--mission-smoke-2026-12-23` و Remote `https://github.com/telar-lab/engineering-system.git`، عملیات Claim (`8a38a526328ddf8270463aab49c814a3461439da`، Revision 1، وضعیت `active`)، Heartbeat (`59a782e1517105f6e26f57d4b579c4f82b413a96`، Revision 2) و Release (`15e4dd8dea931f75e6237d87f754d964b643cf87`، Revision 3، وضعیت `released`) همگی با Exit Code `0` پذیرفته شدند و Ref نهایی `refs/heads/task-leases/engineering-system--mission-smoke-2026-12-23` برابر `15e4dd8d...` است. توکن موقت پس از Release حذف شد.

## F. Toolchain مشترک و Bootstrap

- Manifest نسخه‌دار: `toolchain/manifest.json` با Profileهای `docs`, `lease`, `github-ops`, `frontend`, `backend`, `docker-cli`, `heavy-mysql`, `heavy-mysql-native`, `browser`.
- Checker فقط‌خواندنی: `python3 scripts/toolchain_check.py --check --profile <profile> [--json]`؛ هیچ نصبی انجام نمی‌دهد. Exit `0` فقط وقتی همهٔ ابزارهای Profile موجود و حداقل نسخه را داشته باشند؛ وگرنه `1`.
- مقادیر مشاهده‌شدهٔ MSI (2026-12-23): Git 2.53.0، gh 2.108.0، Node 24.24.0، npm 11.21.3، PHP 8.5.4، Composer 2.9.5، Python 3.14.4، Docker CLI 29.1.3، Compose 2.40.3، jq 1.8.1، curl 8.18.0، flock 2.41.3.
- شکاف‌های تأییدشدهٔ MSI: Docker daemon برای `ciadmin` مجاز نیست (`/var/run/docker.sock` Permission denied)، MySQL/Mysqld نصب نیست، Playwright/Chromium/Firefox/Chrome در PATH `ciadmin` نیست، `pip3` نیست.
- Mac: تمام نسخه‌ها و Profileها **NOT VERIFIED**؛ Runbook Mac مراحل بررسی/نصب را برای اپراتور حاضر در Mac ثبت کرده است.
- هیچ ابزار اضافه‌ای نصب یا حذف نشد؛ هیچ Lockfile یا Gateای تضعیف نشد.

## G. CI خودمیزبان مبتنی بر Capability

- قالب‌های Workflow: `templates/workflows/docs-quality-self-hosted.yml.template`، `standard-tests-self-hosted.yml.template`، `heavy-integration-self-hosted.yml.template`، `release-trusted-ref.yml.template`؛ همه با Labelهای مشترک، Timeout، Concurrency، Permissions حداقلی، Actionهای Pinشده به SHA کامل و محدودیت Ref مورد اعتماد برای Jobهای Secretدار.
- Manifestهای Capability برای پروژه‌های جاری در `project-onboarding/current-projects/` و Validator/Evaluator در `scripts/evaluate_runner_capabilities.py`؛ Labelهای میزبان‌شده/دستگاه در `runs-on` رد می‌شوند و Jobهای Secretدار بدون `trusted_ref_only: true` و `pull_request_enabled: false` رد می‌شوند.
- مسیریابی روی اسنپ‌شات 12:53: engineering-system و Sania به رانر MSI خود واجد شرایط‌اند؛ Otragh `frontend-quality` به `msi-wsl-otragh` می‌رسد اما `backend-quality` به‌دلیل نبود Capability تأییدشدهٔ Docker/MySQL صفر رانر واجد شرایط دارد؛ Dama `docs-quality`/`web-quality` به رانر MSI می‌رسند اما `browser-quality` (Playwright) و `backend-quality` (Docker/MySQL) صفر رانر واجد شرایط دارند. این شکاف‌ها صادقانه به‌عنوان Blocker ثبت شده‌اند.
- در `engineering-system` شاخهٔ این مأموریت: `docs-quality.yml` به `[self-hosted, linux-ci, engineering-system]` منتقل شد و Workflow جدید `dual-workstation-standard.yml` با همین Labelها اضافه شد. PR #44 نیز تغییر مشابهی برای `docs-quality.yml` دارد و باز است؛ تطبیق/تصمیم دربارهٔ آن با مالک است و PR #44 بسته یا Merge نشد.
- وضعیت Workflowهای سایر پروژه‌ها در اسنپ‌شات: Otragh `develop` هنوز `ubuntu-latest`؛ Dama `main` هنوز `ubuntu-24.04`؛ PR #61/#45 و PR #290/#293 باز و بدون Merge. هیچ‌کدام «آمادهٔ Self-hosted» ادعا نشده‌اند.

## H. Onboarding پروژه‌های آینده و سازگاری

- بستهٔ Onboarding (README, AGENTS, Project Profile, Capability Manifest, GitHub Usage, Control Register, Handoff, PR Template, Workflow خودمیزبان) در `project-onboarding/README.md` و Fixture قابل‌اجرا در `project-onboarding/examples/future-project/`.
- Validator ساختاری `scripts/validate_project_onboarding.py` فایل‌های الزامی، JSON Manifest، Labelهای Workflow، نبود `pull_request_target`، Pin بودن Actionها، نبود املای قدیمی و نبود الگوهای Credential را بررسی می‌کند.
- تست سازگاری آینده (`tests/test_project_onboarding.py`) نشان می‌دهد افزودن یک رانر Mac-مانند آنلاین با Label اطلاعاتی `mac` (که در `runs-on` استفاده نمی‌شود) همهٔ Jobهای Fixture را روی هر دو رانر MSI-مانند و Mac-مانند واجد شرایط می‌کند — یعنی منطق Failover با Labelهای مشترک کار می‌کند، بدون ادعای وجود Mac واقعی. همچنین Label میزبان‌شده، Label دستگاه در `runs-on`، املای قدیمی و Handoff گم‌شده باعث خطا می‌شوند.
- توجه: این Validator فقط «سازگاری ساختاری» را ثابت می‌کند، نه وجود رانر، اجرای Workflow، کیفیت اپلیکیشن یا انطباق پروژه.

## I. تداوم تحویل و Otragh Handoff

- سند تحویل: `docs/handoffs/otragh-handoff-2026-12-23.md` طبق Template قابل‌حمل، شامل SHA دقیق `develop` (`32b75892b03302dca680eb81665aaecdd812bc77`) و `main` (`f5dc318fea84b5a448dd99b1025d8f078aa25cff`)، PRها، Issueها، وضعیت Workflowها، Task Lease، Blockerها و «Next Safe Action».
- Issue #286 (`ops: investigate UTM/QEMU clocksource instability and runner idle behavior`) باز است و 28 کامنت دارد؛ رانر `telar-private-ci-otragh` offline بود.
- Issue #295 (`security: remediate Composer dependency advisories exposed by MSI CI`) باز است؛ Run `51021473944` موفق بود، Artifact پچ‌شده SHA-256 `81cc58e2613fd93fa4e0806feef8ca05c90fd503528beda6ab229aa7005802ae` دارد، Lockfile Commit نشده و PR ندارد.
- هیچ Merge/Deployment/Staging/Production/کامیت کد محصول در Otragh انجام نشد.
- Handoffهای پروژه‌های Dama و Sania در همین گزارش/پروفایل‌ها به‌روزرسانی شدند و تغییر کد محصول در آن‌ها انجام نشد.

## J. اصلاح نام‌گذاری رسمی

- نام رسمی شرکت: **Telar Otragh Lab**؛ نام محصول: **Otragh**. شناسه‌های فنی مانند `telar-lab/otragh` و تاریخچهٔ Git تغییر نکردند.
- **Dama (`telar-lab/hossein-mahdavi-services`):** PR #62، شاخهٔ `chore/official-company-name-2026-12-23`، کامیت `a099574121821f699e5215d589f51648964b2dbd`؛ اصلاح معنایی در 6 فایل فعال (`AGENTS.md`، `BASELINE-RECONCILIATION-REPORT.md`، `PROJECT-STATUS.md`، `PROJECT-CHARTER.md`، `DESIGN-SYSTEM-SPECIFICATION.md`، `ENGINEERING-DELIVERY-BASELINE.md`). تست محلی WSL: 4 تست `test_validate_docs` موفق + `validate_docs.py` موفق. Checkهای GitHub برای این PR: `Documentation integrity` FAILURE (Workflow میزبان‌شده/Billing) و `Vercel` FAILURE — نه ناشی از متن تغییر؛ بررسی‌ محلی روی SHA دقیق موفق بود.
- **Engineering System:** گزارش/Runbook قبلی روی شاخهٔ `docs/msi-workstation-readiness-2026-12-19` در کامیت `a1b679a42c0861e03d65ddf7fe96a216eb8e645c` اصلاح و Push شد (PR #43 باز ماند). در `main` و شاخهٔ جدید هیچ املای قدیمی فعال وجود ندارد.
- **Otragh و Sania:** در متن‌های فعال یافت نشد.
- نتیجهٔ Scan نهایی مخازن و Fixture در بخش K ثبت شده است.

## K. پذیرش، تست‌ها و شواهد (حالت‌های A/B/C/D)

### K.1 Mode A — محلی/استاتیک (MSI WSL2)

| شناسه | آزمون | نتیجه |
| --- | --- | --- |
| A1 | `python3 scripts/validate_docs.py` | PASS — `Validated 103 Markdown files: local links and whitespace checks passed.` (محلی WSL2 و همان مرحله در Run پذیرش MSI) |
| A2 | `tests/test_task_lease.py` | PASS — 4 تست؛ Race دو پروسه، Fencing، Expiry Takeover، Audit |
| A3 | `tests/test_evaluate_runner_capabilities.py` | PASS — 6 تست؛ مسیریابی MSI، شکاف‌های Docker/MySQL/Playwright، Failover شبیه‌سازی‌شدهٔ Mac، رد Label ممنوع |
| A4 | `tests/test_toolchain_check.py` | PASS — 4 تست؛ ابزار معتبر/قدیمی/گم‌شده و Manifest واقعی |
| A5 | `tests/test_project_onboarding.py` + Validator روی Fixture | PASS — 6 تست + Validator ساختاری موفق |
| A6 | `toolchain_check.py --check --profile docs` و `lease` | PASS روی MSI |
| A7 | `toolchain_check.py --check --profile all` | FAIL مورد انتظار برای Docker daemon، MySQL بومی و Playwright؛ نقص‌ها ثبت شدند و پنهان نشدند |
| A8 | Scan نام‌گذاری | PASS — اسکن `grep -RIn -iE '\botagh\b'` روی Working Tree این شاخه بدون Hit؛ Dama PR #62 اصلاح شد؛ Otragh و Sania بدون Hit فعال |

جمع تست‌های خودکار محلی اجراشده: **20 تست، همه OK** (در WSL2؛ `Ran 20 tests ... OK`).

### K.2 Mode B — CI خودمیزبان MSI روی GitHub (PR #45)

هر دو Workflow روی PR #45 با Trigger `pull_request`، Labelهای `[self-hosted, linux-ci, engineering-system]` و رانر `msi-wsl-engineering-system` اجرا شدند:

| گردش‌کار | Run ID / Job ID | SHA دقیق Head | نتیجه | جزئیات |
| --- | --- | --- | --- | --- |
| `Documentation Quality` / `Validate documentation` | Run `51299870860` / Job `158471906966` | `816f095ad9ea0c9c56e7e752d5927cb8db6342bf` | **SUCCESS** (۱۷ثانیه؛ 09:38:03–09:38:20 UTC) | تمام Stepها موفق: Set up job, Checkout, Validate Markdown links and formatting, Post Checkout, Complete job |
| `Dual Workstation Standard Acceptance` / `Dual Workstation standard acceptance` | Run `51299871148` / Job `158471908318` | `816f095ad9ea0c9c56e7e752d5927cb8db6342bf` | **SUCCESS** (۱۹ثانیه؛ 09:38:23–09:38:42 UTC) | تمام Stepها موفق: Validate documentation, Run protocol/capability/onboarding tests (20 تست), Check docs toolchain profile, Validate future-project onboarding fixture, Evaluate Engineering System capability manifest |

- API رانر برای هر دو Job: `runner_name=msi-wsl-engineering-system`، `runner_group_name=Default`، `labels=["self-hosted","linux-ci","engineering-system"]`.
- پس از افزودن همین شواهد به گزارش (کامیت مستنداتی بعدی روی همین PR)، Runهای Head نهایی نیز اجرا و نتیجهٔ آن‌ها در کامنت شواهد PR #45 ثبت شد؛ افزودن گزارش، تست‌ها یا Gateها را تغییر نمی‌دهد و Workflowها روی هر Push همین شاخه دوباره اجرا می‌شوند.
- B1/B2/B3: **PASS** برای کامیت `816f095...`؛ B4: هیچ Check میزبان‌شده‌ای در این PR فعال نیست؛ حساب GitHub همچنان برای Workflowهای میزبان‌شدهٔ سایر پروژه‌ها با محدودیت Billing مواجه است (NOT VERIFIED/OPEN برای آن پروژه‌ها).

### K.3 Mode C — چندپروژه‌ای و Parity دو میزبان

| شناسه | وضعیت |
| --- | --- |
| C1 | engineering-system MSI docs/acceptance: **PASS** روی کامیت `816f095ad9ea0c9c56e7e752d5927cb8db6342bf` (Runهای `51299870860` و `51299871148`؛ رانر `msi-wsl-engineering-system`) |
| C2 | Sania smoke: قبلاً روی شاخهٔ PR #6 تأیید شده بود؛ در این مأموریت دوباره اجرا/تغییر نشد؛ Merge state بررسی نشد |
| C3 | Otragh: **NOT VERIFIED / BLOCKED** — Workflowهای `develop` هنوز میزبان‌شده؛ PR #290 گیت‌شده با Issue #286؛ Docker/MySQL روی MSI برای CI تأیید نشده |
| C4 | Dama: **PARTIAL / BLOCKED** — PR #61 باز؛ PR #45 Draft/DIRTY؛ Browser/Backend Capability روی MSI تأیید نشده |
| C5 | Mac UTM Runner آنلاین + Smoke SUCCESS: **NOT VERIFIED** — Mac متصل نشد؛ Issue #286 باز؛ رانر موجود offline |
| C6 | Failover واقعی MSI↔Mac با Labelهای مشترک: **NOT VERIFIED** روی سخت‌افزار واقعی؛ فقط منطق مسیریابی در تست محلی PASS |
| C7 | رفتار صف با خاموش‌بودن همهٔ رانرها: **NOT VERIFIED** در این پاس؛ سیاست Fallback میزبان‌شده را ممنوع می‌کند و تست مستقیم Offline انجام نشد |

### K.4 Mode D — گیت‌های مالک/فیزیکی/تأییدی

| شناسه | مورد | وضعیت |
| --- | --- | --- |
| D1 | فعال‌سازی سیاست POL-20 / DWS در Policy Register | **PROPOSED — نیازمند تأیید مالک** |
| D2 | Merge/Approve PRها | **NOT DONE** — اقدام مالک؛ عامل مجاز نیست |
| D3 | Mac Hardware/AVX/RAM/Storage + UTM + Issue #286 | **NOT VERIFIED** |
| D4 | اثبات Cold Boot برای OpenCode S4U | **NOT VERIFIED** — نیازمند Reboot با تأیید مالک و بررسی Log پس از Boot |
| D5 | iPhone Network/Auth/Device | **NOT VERIFIED** — فقط Server Running محلی PASS |
| D6 | Docker daemon برای CI، MySQL، Playwright | **NOT VERIFIED** — هیچ تغییر Permission/نصب انجام نشد |
| D7 | Billing میزبان‌شده و تصمیم دربارهٔ PR #44 در برابر PR #45 | **OPEN — اقدام مالک**؛ هر دو PR باز و بدون Merge هستند |
| D8 | Staging/Production/Release/Payment/SMS/Credential/Backup | **NOT AUTHORIZED / NOT TOUCHED** |

## L. وضعیت GitHub، PRها و رانرها (اسنپ‌شات 12:53–13:02)

- **engineering-system:** `main` = `67de0bb7...`؛ PR #45 (`feat/dual-workstation-engineering-standard-2026-12-23` @ `816f095ad9ea0c9c56e7e752d5927cb8db6342bf` و کامیت‌های مستنداتی بعدی) باز با Checkهای خودمیزبان موفق؛ PR #44 (CLEAN، Docs SUCCESS)؛ PR #43 (Draft، SHA `a1b679a...` پس از اصلاح نام)؛ PR #42 Draft/DIRTY؛ PRهای #41/#40/#39/#34/#25 باز. هیچ Merge/Approve/Close انجام نشد.
- **otragh:** `develop` = `32b75892...`، `main` = `f5dc318f...`؛ PRهای #296/#294 CLEAN، #293 UNSTABLE، #290 Draft/UNSTABLE (گیت Issue #286)، #288/#287/#283 Draft/UNSTABLE؛ Issue #286 باز (28 کامنت)، Issue #295 باز (4 کامنت).
- **hossein-mahdavi-services:** `main` = `6e49e40a...`؛ PR #62 (نام‌گذاری، `a099574...`، Checkهای میزبان‌شده/Vercel FAIL)؛ PR #61 (Docs میزبان‌شده SUCCESS)؛ PR #45 Draft/DIRTY.
- **sania-elevator-platform:** `main` = `6c6c5dee...`؛ PR #6 CLEAN (Smoke خودمیزبان)، PR #5 CLEAN.
- **رانرها:** 4 رانر MSI آنلاین/Idle (جدول بخش C)؛ رانر Mac/Otragh (`telar-private-ci-otragh`, ID 21) offline با Labelهای `self-hosted, Linux, X64, otragh`. هیچ Runner/Label جدیدی ثبت یا حذف نشد.
- **Workflowهای فعال engineering-system:** `docs-quality.yml` و `dual-workstation-standard.yml` روی Labelهای مشترک؛ هیچ Workflow میزبان‌شده‌ای در این شاخه فعال نیست. Workflowهای پروژه‌های دیگر مطابق بخش G دست‌نخورده مانده‌اند.

## M. iPhone، OpenCode و Mac

| مورد | شاهد | وضعیت |
| --- | --- | --- |
| Server Running | بررسی محلی 13:02: Listener `127.0.0.1:28894` متعلق به PID 9628 (`opencode-cli`)؛ `GET /` → HTTP 200 (15094 بایت) | **PASS** (فقط سمت سرور محلی) |
| Network Reachable | نیازمند مدرک از شبکه/iPhone؛ در این پاس تست نشد؛ هیچ تونل/پورت/فایروال تغییر نکرد | **NOT VERIFIED** |
| Authentication Successful | نیازمند مدرک ورود واقعی iPhone؛ `GET /api/session` محلی 401 است و احراز هویت را ثابت نمی‌کند | **NOT VERIFIED** |
| iPhone Connection Verified | نیازمند مدرک End-to-End از دستگاه iPhone؛ Pairing/QR بازنشانی نشد | **NOT VERIFIED** |
| OpenCode S4U Cold Boot | نیازمند Reboot با تأیید مالک و بررسی Log پس از Boot؛ سرویس زنده ری‌استارت نشد | **NOT VERIFIED** |
| Mac/UTM Parity و Issue #286 | Mac متصل نشد؛ Runbook فقط مستند است؛ Issue #286 باز | **NOT VERIFIED** |

## N. ریسک‌ها، محدودیت‌ها، اقدامات مالک و تحویل نهایی

**ریسک‌ها و محدودیت‌های اصلی:**

1. تا اثبات Mac/UTM، MSI تک‌نقطهٔ شکست است؛ در Offline بودن آن Jobها در صف می‌مانند (که طبق سیاست درست است).
2. Docker daemon، MySQL و Playwright روی MSI برای کاربر CI تأیید نشده‌اند؛ Jobهای Heavy/Browser تا تأیید Capability نباید فعال شوند.
3. Workflowهای Otragh/Dama هنوز میزبان‌شده‌اند و Billing میزبان‌شده مسدود است؛ مهاجرت باید جداگانه و با حفظ Gateها انجام شود.
4. Task Lease تضمین هماهنگی روی Ref است، نه مجوز انجام عملیات جانبی؛ سیستم‌های دارای Side Effect همچنان به Idempotency و تأیید مالک نیاز دارند.
5. استاندارد تا تأیید مالک در Policy Register به‌صورت Proposed است.
6. iPhone Network/Auth/Device، OpenCode Cold Boot و Mac Parity شواهد کافی ندارند.

**اقدامات لازم مالک:**

1. بازبینی و تصمیم دربارهٔ استاندارد DWS/POL-20، ADR و PR این شاخه؛ تعیین تکلیف PR #44 (Docs Self-hosted) در برابر تغییر مشابه در این شاخه؛ رفع یا پذیرش تصمیم دربارهٔ GitHub Billing.
2. اجرای Runbook 22 بخشی Mac توسط اپراتور حاضر در Mac؛ ثبت Hardware/CPU/AVX/RAM/Storage/UTM/Toolchain/Runner/Issue #286 و اثبات Smoke/Queue/Parity.
3. تصمیم دربارهٔ دسترسی Docker برای کاربر CI، MySQL (Container/Native) و Playwright با طرح امنیتی تأییدشده؛ بدون Prune/Volume/Image Delete تا تأیید جداگانه.
4. تصمیم دربارهٔ PRهای Otragh #290/#293/#296 و Issueهای #286/#295 (Lockfile/PR) و فعال‌سازی مهاجرت Workflowها.
5. تصمیم دربارهٔ PRهای Dama #45/#61/#62 و Browser/Backend Capability.
6. تأیید Reboot برنامه‌ریزی‌شده برای اثبات OpenCode Cold Boot و بررسی Log پس از Boot؛ تست فیزیکی iPhone بدون Reset Pairing/QR/Tunnel.
7. تصمیم دربارهٔ موارد تاریخی Backup/VHDX/Docker/Mesa که در این مأموریت دست‌نخورده ماندند.

**تحویل نهایی:** استاندارد دو ایستگاه کاری در PR #45 با کد، تست، Manifest، قالب‌ها، مستندات، Onboarding، Task Lease، اصلاح نام‌گذاری و گزارش A–N تحویل شده است. وضعیت نهایی: **PARTIAL** تا زمان تأیید/ادغام مالک؛ Mode A/B روی MSI PASS هستند، آزمون زندهٔ Task Lease روی GitHub PASS است، و موارد Mac/UTM/Issue #286، Docker/MySQL/Playwright، Billing میزبان‌شده، Cold Boot و iPhone عمداً PARTIAL/NOT VERIFIED باقی مانده‌اند.
