# Project Engineering Profile — Banoye Shomal
**ID:** BANOOYE-SHOMAL | **Version:** 0.1.0 | **Prepared:** 2026-12-10  
**Status:** Partially populated — implementation baseline requires verification

## Product & governance
Client-facing product combining online food-products store, food-making education, catering and ready meals. Product/frontend role: Mohammad (owner-provided context). Backend contributor: Amirhossein (owner-provided context); formal technical owner, customer approver and contract scope need confirmation. Repository/default branch/current SHA: Not recorded; verify before implementation.

## Known product/technical decisions
- Frontend: Next.js App Router, TypeScript, Material UI, Axios, Redux Toolkit.
- Persian RTL; Vazirmatn; green/white palette.
- Planned areas: public storefront, Academy (courses/packages/player/progress/support/membership), dashboard and admin.
- Cart: guest persistence and merge after login.
- Later refactor candidate: common purchasable model for CartItem/OrderItem after MVP.
- Backend context: JavaScript + Node.js; framework/version, API, database and runtime not verified.

## Quality, security & operations
Critical journeys: browse/purchase; guest cart/login merge; enrollment; lesson playback/progress; support/membership; admin. Auth/session, payment, personal data, course entitlements, media access and retention need explicit security review. Environments, hosting, CI, tests, Staging, deployment, rollback, secrets, backup/restore, monitoring, support SLA and production status: Unknown / not verified.

## Next steps
Verify repository/current implementation; reconcile backend/API/data model/payment; design security for accounts/orders/entitlements/media; test cart merge and course access; confirm hosting, CI and recovery before release planning.
