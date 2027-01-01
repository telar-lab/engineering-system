# Security & Privacy Baseline

**نسخه:** Draft v1.0 — Ready for Owner Review

## Public repository boundary (approved addendum POL-07)

The approved [POL-07 Public Repository Data-Handling Standard](36-public-repository-data-handling.md) applies to every Public company repository regardless of this baseline document's draft status. Treat reachable Git history, branches, files, Issues, PRs, comments, releases, Actions logs and artifacts as public. Never publish credentials, personal/customer data, client-confidential material or sensitive infrastructure details. Internal GitHub Projects should remain Private unless explicitly approved; Project privacy does not privatize linked public-repository content.

## Classification
| سطح | نمونه | قاعده |
| --- | --- | --- |
| Public | محتوای تأییدشده برای انتشار | انتشار طبق مجوز |
| Internal | دانش داخلی غیرحساس | دسترسی اعضای مجاز |
| Confidential | قرارداد، داده مشتری، جزئیات زیرساخت | دسترسی محدود و ثبت‌شده |
| Restricted | Password، Token، OTP، Private Key، credential مالی و داده هویتی حساس | Secret Manager/کانال امن؛ هرگز در Git/Notion/Prompt |

## Identity & access
حساب شخصی و قابل انتساب؛ MFA هرجا پشتیبانی می‌شود؛ Least Privilege؛ لغو دسترسی در خروج/تغییر نقش؛ بازبینی فصلی؛ دسترسی اضطراری ثبت و بعداً لغو/بازبینی.

## Secure design
Threat review برای R2/R3؛ AuthN/AuthZ، validation، output encoding، rate limit، session/CSRF/CORS، secrets، logs، dependency و abuse case متناسب با Stack.

## Data lifecycle
برای هر داده هدف، حداقل‌سازی، دسترسی، Provider/محل پردازش، retention، export، deletion و رخداد افشا ثبت شود. الزامات قانون/بازار با مشاور محلی بررسی می‌شوند؛ این سند نظر حقوقی نیست.

## AI data boundary
داده Confidential/Restricted به Provider بیرونی فقط پس از بررسی retention/training، region، subprocessors، access، contractual terms و تأیید مجاز. داده واقعی مشتری در prompt/test corpus بدون مجوز و ناشناس‌سازی ممنوع.

## Vulnerability gate
Finding دارای Severity، Exposure، Owner، remediation، due/review date و Evidence. Critical/High حل‌نشده Release را Block می‌کند مگر Exception محدود و تأییدشده توسط Risk Owner مجاز.

## Secrets
مقدار Secret در مستندات ذخیره نشود؛ فقط نام، Owner و محل امن. در Exposure، دسترسی Revoke/Rotate و شواهد حفظ شود.
