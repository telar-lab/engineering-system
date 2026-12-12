# حاکمیت مهندسی و حق تصمیم

**نسخه:** Draft v1.0 — Ready for Owner Review

## نقش‌ها و پاسخ‌گویی
| نقش | مسئولیت | حق تصمیم در محدوده |
| --- | --- | --- |
| محمد گلی تالاری — Business & Product Lead | محصول، مشتری، اولویت، Scope، UX/Frontend، پیشنهاد تجاری | اولویت و تعهد تجاری طبق Operating Model |
| امیرحسین موحدی قلزم — Technical Lead / CTO Function | معماری، Backend، DB، امنیت فنی، CI/CD، زیرساخت، Review | تصمیم فنی و آمادگی فنی Release |
| سینا علافی — Growth & Business Operations Lead | بازاریابی، CRM، Onboarding، Provider و هماهنگی مشتری | عملیات رشد و مشتری در Scope مصوب |
| Authorized Project/System Owner | مالک محیط/داده/سیستم مشخص | تأیید اقدام حساس در همان محدوده |

هیچ نقش به‌تنهایی اختیار حقوقی، مالکیت یا امضای قرارداد ایجاد نمی‌کند. Project Profile باید Owner و جانشین مجاز هر سیستم را مشخص کند.

## تفکیک Approval
- Business: ارزش، Scope، بودجه و تعهد مشتری.
- Technical: معماری، کیفیت، امنیت و عملیات.
- System Owner: مجوز اقدام روی محیط/داده مشخص.
- Customer Acceptance: تحویل طبق معیار قراردادی.
هیچ‌کدام جای دیگری را نمی‌گیرد.

## طبقه‌بندی ریسک
| سطح | نمونه | کنترل |
| --- | --- | --- |
| R0 | مستندات بدون تغییر رفتار/داده/دسترسی | Diff و محتوای صحیح |
| R1 | تغییر محدود و برگشت‌پذیر با اثر پایین | Issue، PR، Review، تست مرتبط، CI |
| R2 | Auth، Payment، داده مشتری، API، DB، Integration، امنیت یا زیرساخت | R1 + Design/Threat review، Regression، Staging، Recovery |
| R3 | Production، Migration/Restore حساس، عملیات مالی/پیام واقعی، حذف داده، انتشار عمومی یا تغییر دسترسی | R2 + Approval انسانی دقیق برای Action/Target/Environment/SHA |

ریسک بر اساس اثر و برگشت‌پذیری تعیین می‌شود، نه اندازه Diff.

## چرخه تغییر
Request → Risk classify → Design → Implement → Review → Verify → Staging → Approval → Execute → Close.

تأیید باید Action، Target، Environment، Version/SHA، بازه و محدودیت را مشخص کند. تأیید قدیمی یا کلی برای اقدام جدید معتبر نیست.

## Review و جداسازی وظایف
نویسنده تغییر تنها تأییدکننده نیست. Reviewer باید صلاحیت موضوعی داشته باشد. در تیم کوچک، اگر Reviewer مستقل واجدصلاحیت وجود ندارد، شکاف و کنترل جبرانی ثبت شود؛ برای R2/R3 اقدام تا تأمین Review معتبر یا Exception مجاز متوقف می‌ماند. AI review جایگزین Review انسانی مسئول نیست.

## استثنا
Exception شامل Control ID، دلیل، دامنه، اثر، احتمال، Mitigation، پایش، Risk Owner، Approver، Expiry و Evidence است. Agent نمی‌تواند Risk Owner یا Approver باشد.

## ریتم
هفتگی اولویت/WIP؛ دو‌هفته‌ای تحویل؛ ماهانه ریسک/Incident/Dependency؛ فصلی سیاست‌ها و Exceptionها. سیاست‌ها Draft می‌مانند تا تأیید صریح ثبت شود.
