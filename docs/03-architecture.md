# استاندارد معماری و طراحی

**نسخه:** Draft v1.0 — Ready for Owner Review

## اصول
Problem-first؛ Modular by default؛ مرزهای روشن؛ Security/Privacy by design؛ Operability؛ Evolution over rewrite؛ Evidence-based scaling؛ Project autonomy.

## خروجی معماری پروژه
1. System Context: کاربران، سیستم‌های بیرونی و Trust Boundary.
2. Container/Component Map: برنامه‌ها، سرویس‌ها، DB و مسئولیت‌ها.
3. Data Flow: منبع حقیقت، مالک داده، حساسیت، انتقال و Retention.
4. API/Integration Contract: Auth، Error، Versioning، Timeout، Retry، Idempotency و Rate Limit.
5. Environment/Deployment Map: محیط‌ها، Artifact، Secret boundary و وابستگی.
6. NFR: Security، Privacy، Availability، Performance، Accessibility، Maintainability و Cost.
7. ADR برای تصمیم پایدار و Trade-off مهم.

## انتخاب فناوری
Problem Fit، Team Fit، Maturity، Security، Operational Fit، Cost، Evolvability و Interoperability ارزیابی شوند. پیش‌فرض Modular Monolith است؛ Microservices نیازمند استقلال Deploy/Scale/Team یا دلیل عملیاتی قابل اندازه‌گیری و مالک نگهداری‌اند.

## داده و API
برای هر داده Source of Truth، Owner، Classification، Retention، Export/Delete و Backup مشخص شود. Authorization سمت سرور اعمال شود. API contract شامل Error model، versioning و compatibility باشد. Retry محدود و idempotent باشد؛ duplicate/partial failure بررسی شود.

## تغییر DB
Migration نسخه‌بندی‌شده، backward compatibility، حجم/مدت، lock/downtime، data validation، rollback یا recovery و test plan لازم دارد. Rollback همیشه down migration نیست؛ گاهی forward fix امن‌تر است.

## Multi-tenancy
Tenant isolation باید در authz و data access و تست cross-tenant اثبات شود. فیلتر UI یا نام‌گذاری tenant کافی نیست. Backup/export/retention/config هر tenant مستقل بررسی شود.

## Architecture Review
R2/R3 نیازمند review دامنه، داده، امنیت، Failure، API/DB compatibility، migration/recovery، observability، test و cost است. تصمیم Accepted باید Owner و تاریخ داشته باشد.
