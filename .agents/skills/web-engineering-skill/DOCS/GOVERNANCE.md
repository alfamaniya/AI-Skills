# Skill Governance and Releases

## فارسی
- نسخه‌بندی از الگوی Semantic Versioning پیروی می‌کند: MAJOR برای تغییر ناسازگار، MINOR برای قابلیت سازگار، PATCH برای اصلاح.
- هر تغییر پیشنهادی باید هدف، اثر بر CORE و آداپتورها، سازگاری پلتفرم، تست‌ها، ریسک و rollback را شرح دهد.
- قوانین اصلی، مرزهای امنیتی و سطوح اختیار با تغییر خودکار قابل اصلاح نیستند.
- نسخه پیشنهادی باید در محیط آزمایشی بررسی شود.
- انتشار یا جایگزینی نسخه مرجع نیازمند تأیید صریح کاربر است.
- `CHANGELOG.md` تاریخچه قابل ردیابی را نگهداری می‌کند.

## English
- Use Semantic Versioning: MAJOR for breaking changes, MINOR for backward-compatible capabilities, PATCH for fixes.
- Every proposed change must describe intent, impact on CORE and adapters, platform compatibility, tests, risks, and rollback.
- Core policies, security boundaries, and authority levels cannot be changed autonomously.
- Validate candidate releases in a test environment.
- Publishing or replacing the canonical version requires explicit user approval.
- Keep traceable history in `CHANGELOG.md`.
