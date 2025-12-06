# 🎬 دانلودر و استریم ویدیو برای CapRover

سیستم کامل دانلود و استریم ویدیو با معماری تمیز و اصول SOLID برای سرور CapRover

## ✨ ویژگی‌ها

- ✅ **دانلود سریع**: استفاده از aria2 با پشتیبانی از چند اتصال همزمان
- ✅ **استریم ویدیو**: پخش ویدیو بدون نیاز به فیلترشکن
- ✅ **رابط وب زیبا**: رابط کاربری فارسی و ریسپانسیو
- ✅ **مدیریت دانلودها**: توقف، ادامه و حذف دانلودها
- ✅ **معماری تمیز**: پیاده‌سازی با Design Patterns و SOLID Principles
- ✅ **سازگار با CapRover**: آماده برای استقرار روی CapRover

## 🏗️ معماری پروژه

```
.
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Configuration (Singleton Pattern)
│   ├── models/              # Data models (Pydantic)
│   │   ├── __init__.py
│   │   └── download.py
│   ├── services/            # Business logic layer
│   │   ├── __init__.py
│   │   ├── download_service.py  # Download service (Strategy Pattern)
│   │   └── stream_service.py    # Streaming service
│   ├── routers/              # API routes
│   │   ├── __init__.py
│   │   ├── download.py
│   │   └── stream.py
│   └── utils/               # Utility functions
│       ├── __init__.py
│       └── file_manager.py
├── static/
│   └── index.html          # Frontend UI
├── downloads/              # پوشه دانلودها
├── videos/                # پوشه ویدیوها
├── Dockerfile             # Docker image definition
├── captain-definition     # CapRover configuration
├── requirements.txt       # Python dependencies
└── README.md             # این فایل
```

## 📋 پیش‌نیازها

- سرور Ubuntu 24.04 (یا بالاتر)
- CapRover نصب شده روی سرور
- دسترسی به سرور (SSH)

## 🚀 نصب و راه‌اندازی

### مرحله 1: آماده‌سازی پروژه

1. پروژه را روی سرور کلون کنید یا فایل‌ها را آپلود کنید:

```bash
# روی سرور محلی
cd /path/to/project

# یا اگر از Git استفاده می‌کنید
git clone <repository-url>
cd <project-directory>
```

### مرحله 2: استقرار روی CapRover

#### روش 1: از طریق Git (توصیه می‌شود)

1. پروژه را به یک Git repository (GitHub, GitLab, etc.) push کنید
2. در پنل CapRover:
   - روی **"One-Click Apps/Databases"** کلیک کنید
   - یا یک **"New App"** ایجاد کنید
   - نام اپلیکیشن را وارد کنید (مثلاً `downloader`)
   - در بخش **"Deployment Method"** گزینه **"Git"** را انتخاب کنید
   - Repository URL را وارد کنید
   - Branch را مشخص کنید (معمولاً `main` یا `master`)
   - روی **"Connect Repository"** کلیک کنید

#### روش 2: از طریق Dockerfile

1. در پنل CapRover:
   - یک **"New App"** ایجاد کنید
   - نام اپلیکیشن را وارد کنید
   - در بخش **"Deployment"**:
     - **"Deployment Method"** را روی **"Dockerfile"** تنظیم کنید
     - **"Dockerfile Path"** را `./Dockerfile` قرار دهید
     - **"Captain Definition File Path"** را `./captain-definition` قرار دهید

2. فایل‌های پروژه را آپلود کنید یا از Git استفاده کنید

### مرحله 3: تنظیمات CapRover

1. بعد از استقرار، در تنظیمات اپلیکیشن:
   - **Port Mapping**: پورت 80 را به container port 80 متصل کنید
   - **Volumes** (اختیاری): اگر می‌خواهید دانلودها و ویدیوها را نگه دارید:
     ```
     /var/lib/docker/volumes/captain--<app-name>--downloads:/app/downloads
     /var/lib/docker/volumes/captain--<app-name>--videos:/app/videos
     ```

2. **Environment Variables** (اختیاری):
   ```
   ARIA2_HOST=localhost
   ARIA2_PORT=6800
   ARIA2_SECRET=your-secret-key-here
   MAX_CONCURRENT_DOWNLOADS=5
   DEFAULT_CONNECTIONS=16
   ```

### مرحله 4: فعال‌سازی HTTPS (اختیاری اما توصیه می‌شود)

1. در CapRover، به بخش **"HTTP Settings"** بروید
2. دامنه خود را اضافه کنید
3. **"Enable HTTPS"** را فعال کنید
4. CapRover به صورت خودکار SSL certificate از Let's Encrypt دریافت می‌کند

## 📖 استفاده

### دسترسی به رابط وب

بعد از استقرار موفق، به آدرس زیر دسترسی داشته باشید:

- اگر دامنه تنظیم کرده‌اید: `https://your-domain.com`
- یا از طریق CapRover: `https://your-app-name.your-caprover-domain.com`

### افزودن دانلود

1. به تب **"دانلودها"** بروید
2. لینک دانلود را وارد کنید
3. (اختیاری) نام فایل و تعداد اتصال همزمان را تنظیم کنید
4. روی **"شروع دانلود"** کلیک کنید

### مشاهده ویدیوها

1. فایل‌های ویدیو را در پوشه `videos/` قرار دهید
2. به تب **"ویدیوها"** بروید
3. ویدیوها به صورت خودکار لیست می‌شوند
4. روی ویدیو کلیک کنید تا پخش شود

### API Endpoints

#### دانلودها

- `POST /api/downloads/add` - افزودن دانلود جدید
- `GET /api/downloads/list` - لیست تمام دانلودها
- `GET /api/downloads/{gid}` - اطلاعات یک دانلود
- `POST /api/downloads/{gid}/pause` - توقف دانلود
- `POST /api/downloads/{gid}/resume` - ادامه دانلود
- `DELETE /api/downloads/{gid}` - حذف دانلود
- `GET /api/downloads/files/list` - لیست فایل‌های دانلود شده
- `GET /api/downloads/health/aria2` - بررسی وضعیت aria2

#### استریم

- `GET /api/stream/videos` - لیست ویدیوها
- `GET /api/stream/video/{filename}` - استریم ویدیو
- `GET /api/stream/video/{filename}/info` - اطلاعات ویدیو

#### عمومی

- `GET /` - رابط وب
- `GET /health` - بررسی سلامت سیستم

## 🔧 تنظیمات پیشرفته

### تنظیم aria2

aria2 به صورت خودکار در Dockerfile نصب و راه‌اندازی می‌شود. برای تنظیمات بیشتر، می‌توانید Dockerfile را ویرایش کنید:

```dockerfile
# در CMD، پارامترهای aria2 را تغییر دهید
aria2c \
  --enable-rpc \
  --rpc-listen-all \
  --rpc-allow-origin-all \
  --rpc-listen-port=6800 \
  --dir=/app/downloads \
  --max-connection-per-server=32 \
  --split=32 \
  --min-split-size=1M \
  --max-overall-download-limit=0 \
  --daemon=true
```

### افزایش سرعت دانلود

برای دانلودهای سریع‌تر:

1. تعداد اتصال همزمان را افزایش دهید (تا 32)
2. `max-overall-download-limit` را روی 0 (بدون محدودیت) قرار دهید
3. از سرور با پهنای باند بیشتر استفاده کنید

### مدیریت فضای دیسک

برای جلوگیری از پر شدن دیسک:

1. به صورت منظم فایل‌های دانلود شده را بررسی کنید
2. از Volume های Docker برای ذخیره‌سازی خارجی استفاده کنید
3. یک cron job برای پاکسازی فایل‌های قدیمی تنظیم کنید

## 🐛 عیب‌یابی

### aria2 متصل نمی‌شود

1. بررسی کنید که aria2 در container در حال اجرا است:
   ```bash
   docker exec -it <container-name> ps aux | grep aria2
   ```

2. لاگ‌های container را بررسی کنید:
   ```bash
   docker logs <container-name>
   ```

3. پورت 6800 در container باز است

### دانلودها شروع نمی‌شوند

1. بررسی کنید که aria2 RPC در دسترس است
2. لینک دانلود معتبر است
3. سرور به اینترنت دسترسی دارد

### ویدیوها پخش نمی‌شوند

1. بررسی کنید که فایل در پوشه `videos/` قرار دارد
2. فرمت ویدیو پشتیبانی می‌شود (mp4, mkv, avi, mov, webm, flv, m4v)
3. مرورگر از HTML5 video پشتیبانی می‌کند

## 🔒 امنیت

- برای استفاده در production:
  - از HTTPS استفاده کنید
  - یک secret key برای aria2 تنظیم کنید
  - دسترسی به API را محدود کنید (می‌توانید authentication اضافه کنید)
  - فایل‌های حساس را در volume های جداگانه نگه دارید

## 📝 Design Patterns استفاده شده

- **Singleton Pattern**: در `Config` class
- **Strategy Pattern**: در `DownloadService` برای پشتیبانی از چندین download backend
- **Repository Pattern**: در `FileManager` برای مدیریت فایل‌ها
- **Dependency Injection**: در routers و services

## 🎯 اصول SOLID

- **S**ingle Responsibility: هر کلاس یک مسئولیت دارد
- **O**pen/Closed: قابل توسعه بدون تغییر کد موجود
- **L**iskov Substitution: interfaces قابل جایگزینی
- **I**nterface Segregation: interfaces کوچک و متمرکز
- **D**ependency Inversion: وابستگی به abstractions نه implementations

## 📄 لایسنس

این پروژه برای استفاده شخصی و تجاری آزاد است.

## 🤝 مشارکت

برای بهبود پروژه، Pull Request ارسال کنید یا Issue ایجاد کنید.

## 📞 پشتیبانی

در صورت بروز مشکل، Issue در repository ایجاد کنید.

---

**نکته**: این سیستم برای استفاده شخصی و قانونی طراحی شده است. لطفاً قوانین کپی‌رایت را رعایت کنید.

