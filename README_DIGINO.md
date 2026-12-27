# Digino macOS (Rebranded telegram-macos)

نسخه کاملاً شخصی‌سازی‌شده و ریبرندشده‌ی پیام‌رسان **Digino (دیجی‌نو)** با تم لوکس **Obsidian Black + Electric Violet-Blue**، پک ۱۰ لوگوی اختصاصی ساخته‌شده با **Nano Banana**، برندینگ کامل تمام قابلیت‌ها با پیشوند **Digi** (`Digi Premium`، `Digi Stars`، `Digi Stories`، `Digi Cloud`، `Digi Boost`، `Digi Gifts`) و پشتیبانی از **سرور اختصاصی MTProto شما**.

## اتصال به سرور اختصاصی خودتان
```bash
python3 scripts/apply-digino-server.py YOUR_SERVER_IP_OR_DOMAIN 443
```
فایل تنظیمات مرکزی در `digino-server.config.json` قرار دارد و کیت Docker سرور اختصاصی (Teamgram MTProto + PostgreSQL + CyDrive) در ریپازیتوری اصلی [`digino-messenger`](https://github.com/amirabbas91a/digino-messenger) آماده است.

## تغییرات انجام‌شده در این ریپازیتوری
- **ریبرندینگ کامل به Digino**: تغییر نام اپ، شناسه پکیج/مانیفست و تمامی رشته‌های کاربری (`Digi Premium`، `Digi Stars`، `Digi Stories`، `Digi Business`، `Digi Cloud` و...)
- **تم اختصاصی Obsidian Black + Electric Violet-Blue**: `#07070D` / `#0E101C` به‌همراه رنگ‌های اکسنت `#4B6BFF` و `#7C3AED`
- **پک لوگوهای Nano Banana**: جایگزینی آیکون‌های اصلی اپ + قرار دادن کل پک ۱۰ لوگوی اختصاصی بخش‌ها در پوشه دارایی‌ها
- **پچ سرور اختصاصی MTProto** + **GitHub Actions CI** برای ساخت خودکار خروجی
