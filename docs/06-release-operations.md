# Release, Change & Environment Management

**نسخه:** Draft v1.0 — Ready for Owner Review

## تعاریف
Change، Build/Artifact، Deploy، Release و Approval جدا هستند. Approval باید Action، Target، Environment، Version/SHA و Scope را تعیین کند.

## محیط‌ها
Local/Development، CI، Preview/Test، Staging و Production؛ هر پروژه فقط محیط‌های لازم را تعریف می‌کند. داده Production در محیط پایین‌تر ممنوع است مگر با مجوز، حداقل‌سازی و ناشناس‌سازی ثبت‌شده.

## Release Candidate
Project/Release ID، Commit SHA، Artifact/Build provenance، محیط، نسخه فعلی، CI دقیق SHA، QA report، Security/Dependency status، migration plan، Backup/Recovery، rollback، approvers، operator و monitoring.

## Release gates
1. Build قابل ردیابی و CI موفق.
2. QA و Acceptance PASS.
3. Security/Dependency تعیین تکلیف.
4. Monitoring، Runbook، Backup/Recovery و Rollback آماده.
5. Staging smoke و مسیرهای حیاتی تأیید.
6. Approval دقیق برای محیط/نسخه/عملیات.
7. Post-release smoke، سلامت، خطا و نتیجه ثبت.

اگر Gate الزامی اجرا نشده، وضعیت BLOCKED است.

## Migration
نسخه‌بندی‌شده در کنترل نسخه؛ preflight، lock/downtime، compatibility، حجم، data validation، backup و recovery. Expand/Migrate/Contract در صورت نیاز. Migration مخرب و Production restore سطح R3 است.

## Rollback
Baseline قبل از انتشار؛ criteria توقف؛ مسئول اجرا؛ rollback/disable/forward fix؛ smoke و verification. اگر rollback امن نیست، recovery plan جایگزین پیش از Approval لازم است.

## Emergency change
فقط برای کاهش آسیب فوری؛ Incident و Owner approval؛ اقدام حداقلی؛ حفظ Timeline؛ سپس Review، تست، مستندات و Postmortem. مسیر اضطراری مجوز دائمی دورزدن کنترل نیست.

## Operations
Project Profile باید Owner، health, logs, metrics, alerts، backup/restore، RPO/RTO، Cron/Queue، provider، support و cost را تعریف کند. SLI/SLO داخلی و SLA قراردادی یکی نیستند.
