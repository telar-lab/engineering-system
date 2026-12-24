# گزارش نهایی استاندارد مهندسی دو ایستگاه کاری — 2026-12-24 (نسخه ۱.۱ Active-Active)

**نظام:** Telar Otragh Lab Engineering System — **استاندارد مهندسی دو ایستگاه کاری (Dual Workstation Engineering Standard)**
**شاخه:** `feat/dual-workstation-engineering-standard-2026-12-23` — Pull Request [#45](https://github.com/telar-lab/engineering-system/pull/45)
**زمان تهیه:** 2026-12-24 (UTC) — نسخهٔ ۱.۰ در 2026-12-23 ثبت شده بود و متن کامل آن در تاریخچهٔ Git همین فایل قابل مشاهده است.
**وضعیت کلی:** **PARTIAL — معماری Active-Active تصویب و در Otragh PR #298 پیاده‌سازی شد؛ تأیید مالک، تکمیل Gateهای Mac و PRهای باز باقی است. هیچ مورد نامعلومی PASS گزارش نشده است.**

> این گزارش هیچ توکن، رمز، لینک Pairing، QR، کلید خصوصی، آدرس تونل یا داده مشتری ندارد. هیچ تغییر Production، `deploy/production`، `main`، Secret، sudo، Docker-group یا تنظیمات میزبان انجام نشد.

## A. خلاصه اجرایی

معماری نهایی: **MSI (WSL2) و Mac/UTM دو میزبان Active-Active و هم‌سطح هستند.** هر دو می‌توانند Full Quality، تست، Build و Release Packaging انجام دهند. هیچ میزبانی Primary یا Backup نیست و هیچ Jobی به میزبان مشخص پین نمی‌شود. اگر یکی Offline باشد، دیگری Jobهای صف را اجرا می‌کند.

- **مسیریابی:** Labelهای مشترک capability-based (`self-hosted, linux-ci, <repo>` برای engineering-system؛ `self-hosted, Linux, X64, otragh` برای Otragh). Label دستگاه فقط اطلاعاتی است و در `runs-on` استفاده نمی‌شود.
- **موازی‌سازی:** Jobهای مستقل Quality هیچ concurrency سراسری ندارند. هر Runner در هر لحظه یک Job با MySQL مستقل و پورت پویا اجرا می‌کند.
- **Task Lease/Fencing:** تنها Task مشترک (انتشار `deploy/staging` در Otragh) گروه concurrency اختصاصی `backend-cpanel-release` با `cancel-in-progress: false` دارد؛ Fencing نهایی push فقط Fast-Forward است. پروتکل `scripts/task_lease.py` نیز برای هماهنگی تسک‌های مشترک بین دو دستگاه با تست race/fencing/expiry آماده است.
- **شاهد هویت میزبان:** Workflowهای Otragh در گام `Record runner identity` مقدارهای `runner_name`، `runner_agent_id`، `hostname`، سیستم‌عامل، Kernel و Fingerprint کوتاه `/etc/machine-id` را ثبت می‌کنند؛ نام Runner به‌تنهایی مدرک هویت نیست.

## B. وضعیت واقعی میزبان‌ها (2026-12-24)

| مورد | MSI (WSL2) | Mac/UTM |
| --- | --- | --- |
| نقش | میزبان Active-Active | میزبان Active-Active |
| Runner Otragh | `msi-wsl-otragh` (id 22) — در آخرین اسنپ‌شات Offline | `telar-private-ci-otragh` (id 21) — Online؛ hostname `telar-private-ci` |
| Docker | Rootful موجود برای Quality (Run #51311649840) | Rootless با کاربر `github-runner`، بدون sudo و بدون Docker-group؛ Run #51594451736 SUCCESS |
| Full Quality Otragh | Run #51311649840 SUCCESS روی `develop` SHA `fe92312ad767c0ee106b2dba680cc10842327b23` | Attempt 1: Run #51596691283 — Frontend و 397 تست Backend موفق؛ شکست فقط در Package smoke به‌دلیل نبودن `rsync`. ابزارها نصب/تأیید شد: rsync 3.5.2، perl 5.40.1، shasum 6.04. Attempt 2: Run #51596755507 روی SHA `4e26c4fd56f4aa516069be5718d59f0cf386921d` — نتیجه در PR #298 ثبت می‌شود. |
| Staging packaging Otragh | Run #51312528550 SUCCESS | پس از سبز شدن Full Quality همان SHA و dispatch رسمی قابل اجراست |

## C. تغییرات 2026-12-24

- Otragh PR #298: بازگرداندن Labelهای مشترک روی هر دو Workflow رسمی؛ حذف concurrency سراسری از Quality؛ Task Lease انتشار با گروه `backend-cpanel-release`؛ گام هویت میزبان؛ تشخیص خودکار Docker Rootless؛ پورت پویا و Image fallback تأییدشدهٔ MySQL؛ به‌روزرسانی `docs/operations/QUALITY_GATE_POLICY_FA.md`.
- Engineering System PR #45: ADR-0001، طرح پذیرش DWS-006، Handoff قابل‌حمل Otragh، Capability Manifest Otragh و Inventory Runnerها با معماری Active-Active و بدون نقش Primary/Backup هماهنگ شدند.
- تست‌ها و Gateها حذف، Skip یا تضعیف نشدند.

## D. Task Lease و هماهنگی

- Claim با compare-and-swap روی `refs/heads/task-leases/<task-key>` انجام می‌شود؛ فقط یک برنده دارد. توکن Fencing فقط به‌صورت SHA-256 ذخیره می‌شود؛ Heartbeat/Release با توکن اشتباه یا منقضی رد می‌شود؛ Takeover با `lease_generation` بیشتر انجام می‌شود.
- در سطح Workflow: Jobهای مستقل موازی‌اند؛ برای Task مشترک انتشار، concurrency گروه `backend-cpanel-release` نقش Lease و push فقط Fast-Forward نقش Fence را دارد.

## E. موارد تأییدنشده و Blockerها

- نتیجهٔ نهایی Attempt 2 روی Mac و Run دقیق آخرین SHA شاخهٔ PR #298 هنوز کامل نشده است؛ تا سبز شدن آن‌ها Parity کامل Mac و آمادگی Merge ادعا نمی‌شود.
- CI مخزن engineering-system برای این شاخه در صف است و به Runner واجد شرایط (MSI) نیاز دارد که در آخرین اسنپ‌شات Offline بود.
- درصد/ظرفیت طولانی‌مدت Mac/UTM و Issue #286 باز است؛ Issue #286 برای مشاهدهٔ پایداری باز می‌ماند.
- تطابق دقیق PHP 8.4.x روی Mac (نسخهٔ مشاهده‌شده 8.5.4) ادعا نمی‌شود.
- سیاست POL-20 هنوز **Proposed** است و فعال‌سازی آن تأیید مالک می‌خواهد.
- `develop` و `main` واگرا هستند و ادغام مستقیم ممنوع است.

## F. گام بعدی امن

1. تکمیل و بررسی Run دقیق آخرین SHA PR #298 و ثبت نتیجه و هویت میزبان؛ سپس Merge فقط پس از سبز شدن Gateها.
2. پس از Merge، تأیید Full Quality روی SHA دقیق `develop`.
3. Dispatch رسمی `backend-cpanel.yml` روی `develop` برای Staging پس از سبز شدن Gate همان SHA.
4. رفع Blocker CI مخزن engineering-system (Runner واجد شرایط) و تکمیل بازبینی مالک برای PR #45.

## G. پیوندهای شاهد

- Otragh PR #298: https://github.com/telar-lab/otragh/pull/298
- Rootless Docker smoke: https://github.com/telar-lab/otragh/actions/runs/51594451736
- Mac Attempt 1: https://github.com/telar-lab/otragh/actions/runs/51596691283
- Mac Attempt 2: https://github.com/telar-lab/otragh/actions/runs/51596755507
- MSI Full Quality: https://github.com/telar-lab/otragh/actions/runs/51311649840
- MSI Staging packaging: https://github.com/telar-lab/otragh/actions/runs/51312528550
- ADR-0001: `docs/adr/ADR-0001-dual-workstation-engineering-standard.md`
- Acceptance Plan: `docs/36-dual-workstation-acceptance-test-plan.md`
- Handoff: `docs/handoffs/otragh-handoff-2026-12-23.md`
