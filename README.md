# Modera

دموی فارسی و راست‌چین سامانهٔ نوبت‌دهی پزشکی، با چهار پنل وب، دو بازوی بله و بک‌اند n8n و PostgreSQL.

## شروع

- [راهنمای راه‌اندازی فارسی](README-fa.txt)
- [سند معماری](docs/Architecture-fa.pdf)
- [گردش‌کار n8n](backend/Modera-n8n.json)
- [طرح و دادهٔ آزمایشی PostgreSQL](backend/demo.sql)

فایل‌های Patient.html، Doctor.html، Reception.html و Technical.html پنل‌های مستقل‌اند. برای فعال شدن عملیات، پس از راه‌اندازی بک‌اند نشانی نمونهٔ وب‌هوک در dist/app.js را با نشانی محیط آزمایشی خود عوض کنید و `python build.py` را اجرا کنید. اعتبارنامه‌های مدل، پایگاه داده و بله را در n8n تنظیم کنید.

آزمون محلی منطق تصمیم‌گیری

```sh
node backend/flow/test.cjs
```

این دمو با دادهٔ ساختگی و ورود آزمایشی اجرا می‌شود.
