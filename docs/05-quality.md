# Quality Engineering & QA

**نسخه:** Draft v1.0 — Ready for Owner Review

## Test layers
Unit؛ component/UI؛ integration؛ contract/API؛ end-to-end؛ security؛ performance/load؛ accessibility؛ manual exploratory. انتخاب بر اساس ریسک و مسیرهای حیاتی است.

## Risk-based minimum
| تغییر | تست پایه |
| --- | --- |
| R0 docs | Link/content review |
| R1 UI/logic محدود | Unit/component و regression مسیر متأثر |
| R2 API/DB/Integration | Unit + integration + contract/schema + regression + security + Staging |
| Auth/Payment/Financial | Negative authorization، duplicate/idempotency، reconciliation، audit و recovery |
| R3 Production | تمام Gateهای R2 + smoke/health + Approval |

## Test case
ID، requirement، precondition، data، steps، expected، actual، status، environment، build/SHA، evidence و defect link.

## QA status
PASS: تمام Gateهای لازم موفق؛ FAIL: تست الزامی شکست؛ BLOCKED: پیش‌نیاز/مجوز/محیط موجود نیست؛ NOT RUN: اجرا نشده؛ NOT APPLICABLE: دلیل و تأیید دارد. NOT RUN هرگز PASS نیست.

## Defect severity
Critical: امنیت/داده/مالی یا مسیر حیاتی گسترده؛ High: قابلیت اصلی یا چند مشتری؛ Medium: اثر محدود با workaround؛ Low: جزئی. Severity از Priority جداست.

## QA report
Release Candidate SHA، Environment/Runtime، Scope، Tests run/pass/fail/blocked/not run، Defects، Known limitations، Evidence، نتیجه و Reviewer/زمان.

## Quality metrics
Escaped defects، reopen، flaky tests، critical journey coverage، change failure، recovery time و incident recurrence. Coverage خام به‌تنهایی کیفیت نیست. تست flaky باید ثبت و اصلاح شود؛ quarantine دارای Owner و Expiry است.
