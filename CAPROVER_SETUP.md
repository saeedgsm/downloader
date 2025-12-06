# 🚀 راهنمای سریع نصب روی CapRover

## روش 1: استقرار از طریق Git (توصیه می‌شود)

### مرحله 1: آپلود پروژه به Git

```bash
# اگر از Git استفاده نمی‌کنید، ابتدا repository ایجاد کنید
git init
git add .
git commit -m "Initial commit"
git remote add origin <your-git-repo-url>
git push -u origin main
```

### مرحله 2: اتصال به CapRover

1. وارد پنل CapRover شوید
2. روی **"Apps"** کلیک کنید
3. **"New App"** را انتخاب کنید
4. نام اپلیکیشن را وارد کنید (مثلاً `downloader`)
5. روی **"Create New App"** کلیک کنید

### مرحله 3: تنظیم Deployment

1. در صفحه اپلیکیشن، به بخش **"Deployment"** بروید
2. **"Deployment Method"** را روی **"Git"** تنظیم کنید
3. Repository URL را وارد کنید:
   ```
   https://github.com/your-username/your-repo.git
   ```
4. Branch را مشخص کنید (معمولاً `main`)
5. روی **"Connect Repository"** کلیک کنید

### مرحله 4: تنظیم Build Settings

1. **"Dockerfile Path"** را `./Dockerfile` قرار دهید
2. **"Captain Definition File Path"** را `./captain-definition` قرار دهید
3. روی **"Save & Update"** کلیک کنید

### مرحله 5: تنظیم HTTP Settings (اختیاری)

1. به بخش **"HTTP Settings"** بروید
2. دامنه خود را اضافه کنید (مثلاً `downloader.yourdomain.com`)
3. **"Force HTTPS by redirecting all HTTP traffic to HTTPS"** را فعال کنید
4. روی **"Save & Update"** کلیک کنید

### مرحله 6: تنظیم Environment Variables (اختیاری)

1. به بخش **"App Configs"** بروید
2. در بخش **"Environment Variables"**:
   ```
   ARIA2_SECRET=your-secret-key-here
   MAX_CONCURRENT_DOWNLOADS=5
   DEFAULT_CONNECTIONS=16
   ```
3. روی **"Save & Update"** کلیک کنید

### مرحله 7: تنظیم Volumes (برای نگه‌داری فایل‌ها)

1. به بخش **"Volumes"** بروید
2. Volume های زیر را اضافه کنید:
   ```
   /app/downloads → /captain/downloads
   /app/videos → /captain/videos
   ```
3. روی **"Save & Update"** کلیک کنید

## روش 2: استقرار از طریق CLI

### نصب CapRover CLI

```bash
npm install -g caprover
```

### استقرار

```bash
# Login to CapRover
caprover login

# Deploy app
caprover deploy -t <your-app-token>
```

## بررسی وضعیت

بعد از استقرار، می‌توانید وضعیت را بررسی کنید:

1. در پنل CapRover، به بخش **"App Details"** بروید
2. لاگ‌ها را بررسی کنید
3. به آدرس اپلیکیشن بروید و تست کنید

## عیب‌یابی

### Build ناموفق

- بررسی کنید که Dockerfile و captain-definition درست هستند
- لاگ‌های build را بررسی کنید

### اپلیکیشن اجرا نمی‌شود

- بررسی کنید که پورت 80 درست تنظیم شده است
- لاگ‌های container را بررسی کنید
- بررسی کنید که aria2 در حال اجرا است

### aria2 متصل نمی‌شود

- بررسی کنید که aria2 در container در حال اجرا است
- Environment variables را بررسی کنید
- پورت 6800 در container باز است

## نکات مهم

1. **فضای دیسک**: مطمئن شوید که فضای کافی برای دانلودها دارید
2. **پهنای باند**: سرور باید پهنای باند کافی داشته باشد
3. **امنیت**: برای production، حتماً HTTPS و authentication اضافه کنید
4. **بکاپ**: به صورت منظم از فایل‌های مهم بکاپ بگیرید

## دستورات مفید

```bash
# مشاهده لاگ‌ها
caprover logs -a downloader

# Restart app
caprover restart -a downloader

# مشاهده وضعیت
caprover status -a downloader
```

---

**موفق باشید!** 🎉

