# Installation Guide

## فارسی

### ChatGPT
1. یک GPT اختصاصی بسازید.
2. محتوای `PLATFORMS/chatgpt/INSTRUCTIONS.md` را در Instructions قرار دهید.
3. فایل‌های `CORE/` و ماژول‌های مرتبط را به Knowledge اضافه کنید.
4. در صورت نیاز به GitHub، اتصال یا ابزار معتبر را جداگانه فعال کنید و مجوز حداقلی بدهید.
5. دسترسی را با یک Repository آزمایشی و بدون تغییر، اعتبارسنجی کنید.

### Claude
1. فایل `PLATFORMS/claude/CLAUDE-SKILL.md` را به‌عنوان نقطه ورود دستورالعمل Claude استفاده کنید.
2. اسناد `CORE/` و ماژول‌های مرتبط را در Project Knowledge یا فضای قابل دسترس قرار دهید.
3. قابلیت ابزار و دسترسی Repository را جداگانه بررسی کنید.

### GitHub
1. پس از انتخاب Repository و تأیید کاربر، `PLATFORMS/github/AGENTS.md` را در محل مورد انتظار عامل کدنویسی قرار دهید؛ در بسیاری از جریان‌ها ریشه Repository مناسب است.
2. الگوی PR را در `.github/PULL_REQUEST_TEMPLATE.md` قرار دهید.
3. برای مصرف کامل، `CORE/` و `MODULES/` را نیز در Repository نگهداری کنید.
4. دسترسی‌های Actions و توکن‌ها را با اصل حداقل مجوز پیکربندی کنید.

### مهم
این فایل‌ها فقط دستورالعمل هستند. آنها به‌تنهایی ابزار، اتصال، دسترسی API، اجرای کد، یا مجوز Repository ایجاد نمی‌کنند.

## English

### ChatGPT
1. Create a Custom GPT.
2. Paste `PLATFORMS/chatgpt/INSTRUCTIONS.md` into Instructions.
3. Add `CORE/` and relevant module files as Knowledge.
4. If GitHub access is needed, separately enable a valid connector/tool with least privilege.
5. Validate access using a test repository in read-only mode first.

### Claude
1. Use `PLATFORMS/claude/CLAUDE-SKILL.md` as the Claude instruction entry point.
2. Make `CORE/` and relevant modules available in Project Knowledge or the accessible workspace.
3. Verify tool capabilities and repository access separately.

### GitHub
1. After repository selection and user approval, place `PLATFORMS/github/AGENTS.md` where the coding agent expects it; repository root is suitable for many workflows.
2. Place the PR template at `.github/PULL_REQUEST_TEMPLATE.md`.
3. Keep `CORE/` and `MODULES/` in the repository for full policy context.
4. Configure Actions and tokens using least privilege.

### Important
These files are instructions only. They do not independently create tools, connectors, API access, code execution, or repository permissions.
