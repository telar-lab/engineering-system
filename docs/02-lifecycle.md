# چرخه عمر مهندسی، Definition of Ready و Definition of Done

**نسخه:** Draft v1.0 — Ready for Owner Review

## چرخه
G0 Intake → G1 Discovery → G2 Definition → G3 Design → G4 Build → G5 Verify → G6 Release → G7 Operate → G8 Change/Retire.

| Gate | ورودی | خروجی لازم |
| --- | --- | --- |
| Intake | درخواست/ایده | درخواست‌کننده، محصول، مسئله، Owner |
| Discovery | Intake | کاربر، جریان فعلی، ارزش، هزینه، ریسک و گزینه‌ها |
| Definition | Discovery | Scope، Non-goals، Acceptance، NFR، تخمین |
| Design | نیاز فنی و مسئله کاربر | ADR/Architecture، user journeys، information architecture، wireframe/prototype، visual system، Data/API، Failure، Security و Recovery |
| Build | Ready work | Issue، Branch، PR، Review و تست |
| Verify | Candidate | CI، QA، Security، Staging و Known Issues |
| Release | Candidate تأییدشده | Approval، Release record، Smoke و پایش |
| Operate | نسخه فعال | Monitoring، Support، Incident، Backup و هزینه |
| Retire | تصمیم خاتمه | Export، Retention/Deletion، لغو دسترسی و Closure |

## Definition of Ready
مسئله و نتیجه قابل مشاهده؛ کاربران و نقش‌ها؛ Scope و Non-goals؛ Acceptance Criteria قابل تست؛ Business و Technical Owner؛ Risk Class، داده و محیط هدف؛ وابستگی‌ها، محدودیت‌ها و فرضیه‌ها؛ Design برای R2/R3؛ برای تغییرات UI، UX/UI review متناسب با ریسک، critical journeys و responsive/accessibility scope؛ تخمین و Confidence Level. Unknown باید با برچسب Unknown/Assumption ثبت شود.

## Definition of Done
Acceptance اجرا و Evidence ثبت؛ PR Review و CI دقیق همان SHA موفق؛ تست متناسب با ریسک؛ API/DB/Migration/Permission/Integration compatibility بررسی؛ Security/Privacy و Secret review؛ Docs/Changelog/Runbook/Handoff به‌روز؛ برای UI، وضعیت‌های خالی/بارگذاری/خطا/موفقیت، responsive و accessibility baseline بررسی؛ Known limitations و Follow-up ثبت. Release، Deploy و Customer Acceptance جدا هستند.

## WIP
روش شرکت Kanban سبک با برنامه‌ریزی هفتگی و تحویل دو‌هفته‌ای است. سقف پیش‌فرض شرکتی: یک ابتکار محصولی بزرگ و یک تعهد تحویل مشتری فعال؛ پشتیبانی و اضطرار ظرفیت محدود جداگانه دارند. تغییر سقف نیازمند بازبینی ظرفیت است.

## Stop conditions
Owner/Scope/Approval مبهم؛ CI/Test mismatch؛ داده یا Secret در معرض افشا؛ Recovery نامعتبر؛ Critical/High security issue بدون تصمیم؛ هزینه/تعهد بیرونی بدون تأیید؛ یا تعارض قانونی/قراردادی.
