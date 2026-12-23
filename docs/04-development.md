# استاندارد توسعه و Repository

**نسخه:** Draft v1.0 — Ready for Owner Review

## Repository baseline
README با setup/test؛ دستورالعمل پروژه؛ docs؛ CI؛ مالکیت ماژول/پوشه در صورت نیاز؛ و Secret management بیرون از Git.

## Branch و Pull Request
هر تغییر اجرایی از Issue و Branch مستقل و PR عبور می‌کند. الگوی Branch پروژه در Project Profile ثبت می‌شود. شاخه حساس باید در Provider از حذف/force push محافظت و Required Checks مناسب داشته باشد؛ اگر تنظیمات قابل مشاهده/تغییر نیست، وضعیت Unverified ثبت و به Owner/Admin ارجاع شود.

PR باید Problem/Issue، Scope/Non-goals، Risk، نوع تغییر، تست‌ها، CI SHA، DB/API/Security impact، migration/rollback، screenshots/logهای پاک‌سازی‌شده، docs و Known limitations را شامل شود.

## Code Review
بررسی correctness، security، maintainability، compatibility، tests و observability. نویسنده تنها Reviewer نیست. برای R2/R3 Reviewer مستقل و واجدصلاحیت لازم است؛ AI review مکمل است، نه جایگزین.

## CI
Check دقیق همان SHA باید موفق باشد. تغییر Workflow یا تست برای دورزدن Gate ممنوع. شکست تست با حذف/Skip/تضعیف assertion پنهان نمی‌شود. نام Required Check از C
heck Runs واقعی استخراج می‌شود. Merge به معنی Deploy یا Release نیست. در استاندارد Dual Workstation (2026-12-23، پیشنهادی تا تأیید مالک) همهٔ Workflowها فقط با Labelهای Capability خودمیزبان `[self-hosted, linux-ci, <repository-name>]` مسیریابی می‌شوند؛ GitHub-hosted runner و Fallback ابری ممنوع است و Mac تا اثبات Parity فقط مستند باقی می‌ماند (به `docs/31-dual-workstation-engineering-standard.md` و `docs/34-capability-self-hosted-ci.md` مراجعه کنید).

## Dependencies
Lockfile از Package Manager تولید شود؛ دستکاری دستی Lockfile ممنوع. Audit و patch cadence متناسب با Exposure و Runtime. License و supply-chain provenance در پروژه‌های متناسب بررسی شوند.

## Configuration & Secrets
Secret در Secret Manager/Provider؛ فقط نام متغیر و محل امن در مستندات. Rotation/Revoke در رخداد و تغییر نقش. داده Restricted در Prompt/Issue/PR ممنوع.

## پروژه‌های کوچک
اگر Review مستقل یا CI وجود ندارد، محدودیت و کنترل جبرانی ثبت شود؛ وضعیت به‌عنوان کنترل Verified گزارش نشود. R2/R3 بدون Review/Approval معتبر متوقف می‌ماند.
