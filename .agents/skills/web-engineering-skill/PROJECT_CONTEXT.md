# Project Context — Web Engineering Skill

## فارسی
### هدف
ساخت یک Skill ماژولار برای مهندسی ارشد فرانت‌اند و عملیات GitHub با هسته مشترک و آداپتورهای چندپلتفرمی.

### نسخه و محدوده
- نسخه: 1.0.0
- پشته پیش‌فرض پروژه‌های هدف: HTML5، CSS3 و Vanilla JavaScript
- پلتفرم‌ها: ChatGPT، Claude و GitHub

### معماری
CORE مرجع قوانین است؛ MODULES راهنمای تخصصی‌اند؛ PLATFORMS آداپتورند؛ CONFIG تنظیمات پیش‌فرض؛ TEMPLATES الگوها؛ TESTS معیارهای پذیرش؛ DOCS راهنماها.

### تصمیم‌های تأییدشده
- onboarding قبل از تغییر Repository
- تأیید قبل از تغییرات مهم
- تأیید جداگانه برای عملیات مخرب/حساس
- README دوزبانه در تمام پوشه‌ها
- حافظه مستقل برای هر پروژه
- انتشار نسخه Skill فقط پس از تأیید کاربر

### وضعیت
بسته اولیه 1.0.0 ساخته شده است. این نسخه در شاخه اختصاصی Repository مقصد قرار می‌گیرد؛ main دست‌نخورده می‌ماند و Pull Request بدون درخواست جداگانه ساخته نمی‌شود.

### کارهای بعدی
- بازبینی بسته و آزمون نصب در محیط‌های واقعی
- بررسی سازگاری آداپتورها با نسخه و قابلیت‌های جاری پلتفرم‌ها

## English
### Purpose
Build a modular Skill for senior front-end engineering and GitHub operations with a shared core and multi-platform adapters.

### Version and scope
- Version: 1.0.0
- Default target stack: HTML5, CSS3, and vanilla JavaScript
- Platforms: ChatGPT, Claude, and GitHub

### Architecture
CORE is the policy source of truth; MODULES provide specialist guidance; PLATFORMS are adapters; CONFIG stores defaults; TEMPLATES provide reusable documents; TESTS define acceptance; DOCS provide guides.

### Approved decisions
- Repository onboarding before changes
- Approval before material changes
- Separate approval for destructive/sensitive actions
- Bilingual README in every directory
- Isolated memory per project
- User approval before publishing a Skill release

### Status
Initial 1.0.0 package is being added on a dedicated repository branch. The main branch remains untouched; no pull request is created without separate instruction.

### Next steps
- Review package and test installation in real environments
- Check adapter compatibility with current platform versions and capabilities
