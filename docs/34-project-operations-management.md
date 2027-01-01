# مدیریت سبد پروژه‌ها و عملیات اجرایی شرکت

- **شناسه سیاست:** POL-21
- **نسخه:** 1.0.0
- **وضعیت:** APPROVED — EFFECTIVE 2027-01-01
- **مالک پاسخ‌گو:** Company Engineering System Owner
- **دامنه:** تمام پروژه‌ها، محصولات، مشتریان، اعضای تیم، دستیارها و Agentهای Telar Otragh Lab
- **مراجع بالادستی:** POL-00 تا POL-20، به‌ویژه POL-02، POL-10، POL-11، POL-12، POL-13 و POL-20

## 1. هدف و اصل معماری

این سند لایه اجرایی مدیریت کار را روی استانداردهای مهندسی موجود تعریف می‌کند. این سند جایگزین چرخه عمر، DoR/DoD، Project Profile، کنترل‌های ریسک، Change Control یا اختیارات انسانی نیست.

اصل منبع حقیقت:
- **GitHub Issues:** واحدهای قابل‌ردیابی کار، باگ، قابلیت، تصمیم اجرایی و درخواست تغییر.
- **GitHub Projects:** برنامه‌ریزی، اولویت‌بندی، جریان کار، Iteration، Roadmap و نمای سبد پروژه‌ها.
- **GitHub Pull Requests / Actions / Releases:** شواهد تغییر، بازبینی، CI، انتشار و تحویل فنی.
- **Engineering System:** استانداردها، سیاست‌ها، قالب‌ها و قواعد مشترک.
- **Notion Software Business OS:** داشبورد مدیریتی، دانش، تصمیمات شرکت، نمایه پروژه، گزارش‌های خلاصه و Navigation به منابع اصلی؛ نه نسخه موازی تسک‌های فنی.
- **Word/PDF/Excel:** اسناد رسمی مشتری، قرارداد، پیشنهاد، پذیرش و گزارش‌های قراردادی.

هر داده عملیاتی فقط یک منبع اصلی دارد. در صورت تعارض، منبع اصلی همان داده ملاک است و اختلاف باید ثبت و رفع شود؛ همگام‌سازی دستی نباید به دو حقیقت موازی منجر شود.

## 2. تفکیک مفاهیم و سلسله‌مراتب کار

ساختار پیشنهادی برای کارهای نرم‌افزاری:

Portfolio → Project → Phase / Milestone → Epic / Parent Issue → Task / Sub-issue → Branch / PR → CI / QA Evidence → Release → Client Acceptance.

- **Portfolio:** نمای کل شرکت از پروژه‌ها و تعهدات.
- **Project:** محصول یا پروژه مستقل با مالک، هدف، محدوده، وضعیت و مخزن canonical.
- **Phase:** بخش قراردادی/محصولی با خروجی و معیار پذیرش مشخص؛ با Milestone یا Epic مدل می‌شود، نه صرفاً یک Sprint.
- **Milestone:** نقطه تحویل یا نسخه/فاز با تاریخ هدف و معیار خروج.
- **Epic / Parent Issue:** نتیجه یا قابلیت بزرگ که به کارهای کوچک‌تر شکسته می‌شود.
- **Task / Sub-issue:** کوچک‌ترین واحد قابل واگذاری و راستی‌آزمایی.
- **Sprint / Iteration:** ظرف زمانی برای برنامه‌ریزی ظرفیت؛ خودِ آن خروجی محصول نیست.
- **PR:** تغییر قابل بازبینی در کد یا مستندات.
- **Release / Acceptance:** رویدادهای مستقل با Gate و شواهد مخصوص خود.

برای کارهای غیرنرم‌افزاری که در GitHub اجرا نمی‌شوند، منبع اصلی عملیاتی موجود حفظ می‌شود و فقط خلاصه/وابستگی لازم به Portfolio منعکس می‌شود.

## 3. ساختار GitHub Projects

### 3.1 دو سطح مدیریت

1. **Company Portfolio Project:** یک Project مرکزی متعلق به حساب کاربری/سازمان مالک، با آیتم‌های منتخب از مخازن مختلف. این Project برای دیدن وضعیت کل شرکت، ظرفیت، تعهدات، موانع و Milestoneهای کلیدی است؛ نه برای جایگزینی Backlog هر پروژه.
2. **Project Execution Project:** برای هر پروژه فعال و دارای کار اجرایی معنادار، یک Project اختصاصی. Project می‌تواند Issues و PRهای چند مخزن مرتبط را جمع کند. برای پروژه‌های صرفاً Discovery یا متوقف، ایجاد برد کامل الزامی نیست؛ یک نمای سبک/Discovery کافی است.

Projectها باید به مخزن‌های مربوط متصل شوند تا دسترسی سریع از تب Projects مخزن فراهم شود. هیچ Project جدیدی نباید به‌عنوان Issue tracker دوم عمل کند.

### 3.2 فیلدهای پایه پیشنهادی

- **Status:** Backlog, Ready, In Progress, In Review, QA, Blocked, Done, Cancelled.
- **Priority:** P0 Critical, P1 High, P2 Normal, P3 Low.
- **Project / Workstream:** شناسه پروژه و جریان کاری.
- **Phase / Milestone:** فاز یا نقطه تحویل مرتبط.
- **Iteration:** بازه دوهفته‌ای برنامه‌ریزی.
- **Start date / Target date:** فقط وقتی تاریخ واقعاً توافق/برآورد شده باشد.
- **Size / Estimate:** برآورد نسبی یا بازه تلاش؛ نه تعهد قطعی بدون تحلیل.
- **Risk:** R0 تا R3 مطابق مدل شرکت.
- **Client visibility:** Internal, Shareable after review, Client-facing.
- **Release gate:** Not applicable, Build, Verify, Staging, Approval, Released.

فیلدهای مشترک فقط زمانی ایجاد شوند که تصمیم یا گزارش واقعی را بهبود دهند. اطلاعاتی که از Issue یا PR قابل استخراج‌اند دوباره دستی ثبت نشوند.

### 3.3 نماهای استاندارد

Portfolio:
- Portfolio Table — همه پروژه‌ها و وضعیت، Owner، مرحله، Health، Next milestone و آخرین به‌روزرسانی.
- Roadmap — Milestoneها و تاریخ‌های هدف.
- At Risk / Blocked — موانع، ریسک‌ها و تصمیم‌های معوق.
- Recently Updated — تغییرات مهم بازه جاری.

هر Project:
- Board — جریان کار جاری.
- Current Iteration — کارهای Sprint جاری.
- Backlog — کارهای اولویت‌بندی‌شده و آماده برنامه‌ریزی.
- Blocked — کارهای مسدود و علت/اقدام بعدی.
- Milestones / Roadmap — خروجی‌های فازی و نقاط تحویل.
- My Work — فقط نمای شخصی/فردی؛ جایگزین Board تیمی نیست.
- Client Summary — فقط آیتم‌های مجاز برای اشتراک پس از بازبینی انسانی.

## 4. مدل وضعیت و قواعد انتقال

مسیر اصلی:

Backlog → Ready → In Progress → In Review → QA → Done.

وضعیت‌های جانبی:
- **Blocked:** کار شروع شده یا برنامه‌ریزی شده اما مانع مشخص دارد؛ علت، مالک رفع مانع و زمان بازبینی باید ثبت شود.
- **Cancelled:** کار عمداً از Scope خارج شده؛ دلیل و مرجع تصمیم ثبت شود.

قواعد:
- Backlog یعنی کار هنوز متعهد به بازه مشخص نیست.
- Ready یعنی Definition of Ready تکمیل شده و کار قابل شروع است.
- In Progress یعنی مسئول اجرا و فعالیت جاری مشخص است.
- In Review یعنی خروجی آماده بازبینی است؛ PR/سند باید لینک شود.
- QA یعنی بررسی پذیرش/تست مستقل از نویسنده در حال انجام است.
- Done فقط با Definition of Done و شواهد متناسب با ریسک.
- Merge، Deploy، Release، Staging Acceptance و Client Acceptance وضعیت‌های مستقل‌اند؛ Done کردن Issue به‌تنهایی هیچ‌یک را اثبات نمی‌کند.

Status همگام با Issue state و Project workflow باید با احتیاط تنظیم شود. هیچ Automation نباید با بستن Issue، پذیرش مشتری یا Production Release را نتیجه‌گیری کند.

## 5. برنامه‌ریزی و ریتم شرکت

روش پایه شرکت Kanban سبک با برنامه‌ریزی هفتگی و Iteration دوهفته‌ای است؛ Scrum کامل و جلسات روزانه اجباری نیست.

### روزانه — Async Check-in

هر مسئول، در صورت فعالیت روی کار، وضعیت Issue را به‌روز می‌کند:
- دیروز/از آخرین به‌روزرسانی چه خروجی قابل‌مشاهده‌ای ایجاد شد؟
- امروز قدم بعدی چیست؟
- Blocker یا تصمیم موردنیاز چیست؟
- آیا ETA یا Scope تغییر کرده است؟

گزارش باید در Issue/PR یا کامنت مرتبط ثبت شود؛ تکرار گزارش در چند سامانه ممنوع است. جلسه روزانه فقط در صورت نیاز واقعی برگزار می‌شود.

### هفتگی — Portfolio & Project Planning

- مرور اولویت‌ها و تعهدات مشتری/محصول.
- بررسی ظرفیت واقعی افراد و WIP.
- انتخاب کارهای Ready برای هفته و Iteration جاری.
- بررسی وابستگی‌ها، Blockerها و تصمیم‌های باز.
- اصلاح پیش‌بینی Milestoneها با دلیل و ثبت تغییر.
- اعلام کارهایی که عمداً شروع نمی‌شوند.

### هر دو هفته — Iteration Review

- نمایش خروجی‌های واقعی و لینک PR/CI/QA.
- مقایسه Planned vs Completed بدون تبدیل آن به امتیاز فردی.
- بررسی کارهای منتقل‌شده و علت آن.
- مرور باگ‌های برگشتی، ریسک و بدهی فنی.
- Retrospective کوتاه و انتخاب حداکثر 1–2 بهبود عملی.

### پایان فاز / تحویل

- کنترل معیارهای پذیرش هر Deliverable.
- وضعیت PASS / FAIL / BLOCKED / NOT APPLICABLE با Evidence.
- ثبت Known Issues، موارد خارج از Scope و وابستگی‌ها.
- Staging Acceptance و Production Approval مطابق POL-02/POL-10 و کنترل R3.
- گزارش تحویل مشتری و امضای/تأیید مرجع مجاز.

## 6. WIP، ظرفیت و اولویت

- سقف WIP شرکتی در POL-02 حفظ می‌شود؛ افزایش آن نیازمند بازبینی ظرفیت و تصمیم ثبت‌شده است.
- ظرفیت برنامه‌ریزی‌شده حداکثر 70–80٪ ظرفیت قابل‌دسترس باشد تا Review، QA، پشتیبانی، جلسات و اتفاقات پیش‌بینی‌نشده لحاظ شوند.
- کار اضطراری فقط با برچسب Emergency، علت، تصمیم‌گیرنده و اثر بر تعهدات جاری وارد جریان می‌شود.
- P0 فقط برای رخداد امنیتی/داده‌ای/توقف سرویس یا مانع بحرانی واقعی؛ فوریت تجاری بدون تحلیل، P0 نیست.
- هیچ عضو تیم نباید هم‌زمان چند کار اصلی In Progress داشته باشد، مگر استثنا با دلیل ثبت شود.
- اندازه‌گیری فردی بر اساس تعداد Issue، Commit، LOC یا ساعت آنلاین ممنوع است.

## 7. حداقل استاندارد Issue

هر کار اجرایی باید:
1. عنوان نتیجه‌محور و قابل فهم داشته باشد.
2. Project ID، نوع کار و Workstream را مشخص کند.
3. مسئله/هدف و زمینه را شرح دهد.
4. Scope و Non-goals را جدا کند.
5. Acceptance Criteria قابل مشاهده و تست داشته باشد.
6. Owner/Assignee فقط پس از تأیید مسئولیت ثبت شود.
7. Priority، Risk، وابستگی و Milestone/Iteration را در صورت معلوم بودن داشته باشد.
8. لینک Design/ADR/Spec/مستند مرتبط را نگه دارد.
9. شواهد مورد انتظار و DoD را بیان کند.
10. هر ابهام را Unknown/Assumption علامت بزند؛ تاریخ/مالک/تعهد ساخته نشود.

قابلیت بزرگ باید به Parent Issue و Sub-issues شکسته شود. وابستگی‌ها و Blockerها به شکل صریح لینک شوند. کارهای بدون معیار پذیرش وارد Ready نمی‌شوند.

## 8. مدیریت تغییر دامنه و قابلیت جدید

هر درخواست جدید (از مشتری، تیم، تحلیل محصول یا Agent):
1. در Issue یا Change Request ثبت می‌شود.
2. منبع درخواست، مسئله و ارزش آن مشخص می‌شود.
3. اثر بر Scope، معماری، امنیت/حریم خصوصی، تست، هزینه، زمان، ظرفیت، پشتیبانی و قرارداد تحلیل می‌شود.
4. تصمیم آن یکی از Accept / Defer / Reject / Need Discovery است.
5. تغییرات قراردادی/قیمت/زمان/تعهد مشتری فقط پس از تأیید صاحب اختیار انجام می‌شوند.
6. پس از تصمیم، Roadmap/Backlog/Iteration و گزارش مشتری به‌روزرسانی می‌شوند.
7. تاریخچه تصمیم و Scope قبلی حذف نمی‌شود.

پیشنهاد Agent یا عضو تیم به‌تنهایی مجوز افزودن تعهد مشتری نیست.

## 9. گزارش‌دهی و شفافیت مشتری

سه سطح گزارش تعریف می‌شود:

- **Team Daily:** خروجی، قدم بعدی، Blocker، درخواست کمک.
- **Internal Weekly:** وضعیت پروژه، Milestone، پیشرفت قابل‌اثبات، ریسک، ظرفیت، Scope change، هزینه/زمان در صورت وجود داده معتبر.
- **Client Status:** فاز و Deliverableهای قراردادی، موارد تکمیل‌شده و شواهد قابل اشتراک، کار جاری، موارد باقی‌مانده، موانع/نیازهای مشتری، تغییرات مصوب و پیش‌بینی به‌روز.

گزارش مشتری نباید اطلاعات داخلی، جزئیات امنیتی، اسرار، اطلاعات سایر مشتریان، تخمین‌های خام یا Issueهای داخلی غیرقابل‌اشتراک را افشا کند.

### درصد پیشرفت

درصد پیشرفت باید بر اساس وزن Deliverableها یا Acceptance Criteria توافق‌شده محاسبه شود، نه تعداد Issueهای بسته‌شده یا حجم کد.

- وزن‌ها در ابتدای فاز تعریف و با Change Control تغییر می‌کنند.
- فقط خروجی‌های Done و دارای Evidence در صورت کسر وارد می‌شوند.
- کارهای در حال اجرا، Blocked و صرفاً Mergeشده به‌صورت خودکار تکمیل محسوب نمی‌شوند.
- اگر وزن‌دهی یا شواهد کافی وجود ندارد، به‌جای درصد ساختگی از وضعیت مرحله‌ای استفاده می‌شود.
- درصد فاز، درصد Sprint، درصد کد و آمادگی Release چهار مفهوم جدا هستند.

### قالب گزارش هفتگی

- وضعیت کلی: On track / At risk / Blocked / Paused.
- بازه گزارش و آخرین SHA/Release قابل استناد.
- خروجی‌های تکمیل‌شده با لینک.
- کارهای جاری و قدم بعدی.
- Milestone بعدی و تاریخ هدف با Confidence.
- Blocker، ریسک و تصمیم موردنیاز.
- تغییر Scope و اثر آن.
- تست/QA/Staging/Release وضعیت واقعی.
- مواردی که هنوز تأیید مشتری یا مالک لازم دارند.

## 10. اتوماسیون و کنترل‌ها

Automationهای کم‌ریسک:
- افزودن Issue/PRهای منتخب مخازن به Portfolio/Project.
- تنظیم اولیه Status هنگام ورود به Project.
- انتقال وضعیت با رویدادهای قابل‌اعتماد و قابل‌ممیزی.
- ثبت PR/Issue مرتبط و نمایش وضعیت Review/CI.
- آرشیو آیتم‌های قدیمی فقط با شرط روشن و بدون حذف شواهد.

Automationهای ممنوع:
- تبدیل Merge به Client Acceptance.
- تبدیل Issue Closed به Production Released.
- تغییر خودکار Scope/قیمت/موعد قرارداد.
- انتشار گزارش مشتری بدون بازبینی.
- اجرای عملیات R3 یا تغییر دسترسی/داده واقعی.

اتوماسیون باید ابتدا روی Project آزمایشی یا دامنه محدود بررسی و سپس فعال شود. هر Workflow باید مالک، Trigger، اثر، مسیر خطا و امکان بازیابی داشته باشد.

## 11. نقش‌ها

- Company Owner / Product Lead: اولویت سبد، Scope، تعهد مشتری، قیمت/زمان، پذیرش تجاری و مجوز R3.
- Technical Authority: معماری، برآورد فنی، وابستگی، امنیت فنی، Review، QA readiness و آمادگی فنی Release.
- Growth & Business Operations: وضعیت مشتری، هماهنگی، CRM، ورودی درخواست و گزارش تجاری در محدوده مجاز.
- Project Owner: مالک نتیجه و برنامه هر پروژه؛ باید در Project Profile مشخص شود.
- Assignee: مسئول اجرای یک Issue؛ مسئولیت فقط با انتساب/پذیرش روشن.
- Reviewer/QA: ارزیابی مستقل خروجی متناسب با ریسک.
- Client Acceptance Authority: مرجع مشخص‌شده در قرارداد؛ هرگز از روی دسترسی GitHub حدس زده نمی‌شود.

## 12. پذیرش و اجرای مرحله‌ای

### مرحله A — آماده‌سازی مرکزی
- ثبت این استاندارد، قالب‌ها و سیاست در Engineering System.
- تأیید ساختار فیلدها، وضعیت‌ها و نام‌گذاری.
- تعیین مالک Portfolio و Projectهای اجرایی.

### مرحله B — Pilot
- یک Company Portfolio Project.
- یک Project اجرایی برای Otragh (فقط توسعه مجاز؛ Production همچنان قفل).
- یک Project اجرایی برای Dama Gostar.
- یک نمای Discovery برای Sania Elevator، بدون شروع توسعه خارج از مجوز مشتری.
- تطبیق Issueهای موجود؛ انتقال/کپی Issue یا ایجاد tracker موازی ممنوع.

### مرحله C — Adoption
- اتصال Projectها به مخازن صحیح.
- ایجاد نماها و Iterationها.
- تنظیم Automationهای محدود.
- ثبت Project URL و شناسه در Project Profile و Notion.
- آموزش کوتاه اعضا و ثبت مالکیت/مسئولیت واقعی.

### مرحله D — Verification
- یک Issue واقعی از Backlog تا Done با Evidence.
- یک Sprint/Iteration Review.
- یک گزارش هفتگی داخلی.
- یک گزارش مشتری با بازبینی و محدودیت دسترسی.
- ممیزی صحت Status sync، فیلترها، دسترسی و Automation.
- ثبت اصطکاک و اصلاح استاندارد.

این استاندارد به‌تنهایی مجوز تغییر مخزن، انتشار، Staging، Production، حساب، Billing، دسترسی یا تعهد مشتری نیست. مجوزهای خاص هر پروژه و POL-20 همچنان حاکم‌اند.

## 13. شاخص‌ها

ابتدا Baseline جمع‌آوری شود؛ هدف عددی تا پیش از مشاهده داده تعیین نمی‌شود:
- Planned vs Completed per Iteration.
- Cycle Time / Lead Time.
- WIP و Aging Work.
- Blocked Time و علت‌ها.
- Milestone predictability و On-time Acceptance.
- Scope Change Rate.
- Escaped Defects / Reopen Rate.
- Change Failure Rate و Recovery Time.
- QA Evidence Coverage.
- Client reporting freshness.

هیچ شاخصی به‌تنهایی معیار عملکرد فردی نیست.

## 14. منابع رسمی

- GitHub Projects: https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects
- GitHub Issues: https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issues
- Iteration fields: https://docs.github.com/en/issues/planning-and-tracking-with-projects/understanding-fields/about-iteration-fields
- Built-in automations: https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-built-in-automations
- Project best practices: https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/best-practices-for-projects


## 15. قالب‌های اجرایی و استفاده روزمره

برای اجرای یکنواخت این سیاست، قالب‌های زیر مرجع مشترک شرکت هستند:

- [Daily Async Update](../templates/daily-async-update.md): ثبت خروجی قابل مشاهده، قدم بعدی و Blocker در Issue/PR مرجع.
- [Weekly Portfolio & Project Planning](../templates/weekly-planning.md): مرور سبد پروژه‌ها، ظرفیت، WIP، اولویت‌ها، Milestoneها و تصمیم‌ها.
- [Two-Week Iteration Review](../templates/iteration-review.md): Planned vs Completed، شواهد کیفیت، کارهای منتقل‌شده، ریسک و Retrospective.
- [Evidence-based Project Status Report](../templates/project-status-report.md): گزارش داخلی و نسخه قابل اشتراک با مشتری پس از بازبینی.

قالب‌ها راهنمای ثبت هستند، نه سامانه موازی تسک. وضعیت فنی همچنان در GitHub Issues/Projects/PR/Actions باقی می‌ماند؛ Notion فقط نمای مدیریتی و مستندات دانش را نگه می‌دارد.
