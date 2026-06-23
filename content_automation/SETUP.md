# إعداد الإيميل — Gmail App Password

## الخطوات (مرة واحدة فقط)

### 1. فعّلي التحقق بخطوتين
اذهبي إلى: myaccount.google.com/security
فعّلي "التحقق بخطوتين" إذا لم يكن مفعّلًا.

### 2. أنشئي App Password
اذهبي إلى: myaccount.google.com/apppasswords
- الاسم: Content Bot (أو أي اسم)
- انسخي الكلمة السرية المكوّنة من 16 حرف

### 3. اضبطي متغيرات البيئة

**Linux / Mac:**
```bash
export GMAIL_SENDER="إيميلك@gmail.com"
export GMAIL_APP_PASSWORD="xxxx xxxx xxxx xxxx"
export RECIPIENT_EMAIL="3usinesss@gmail.com"
```

**أو أنشئي ملف `.env` في مجلد content_automation:**
```
GMAIL_SENDER=إيميلك@gmail.com
GMAIL_APP_PASSWORD=xxxx xxxx xxxx xxxx
RECIPIENT_EMAIL=3usinesss@gmail.com
```

### 4. شغّلي الأتمتة
```bash
python3 content_automation/scripts/generate_daily_content.py
```

سيُولَّد المحتوى ثم يُرسَل إيميل إلى 3usinesss@gmail.com تلقائيًا.

---

## تدفق العمل

```
توليد المحتوى (يومي)
        ↓
إرسال إيميل HTML بالمحتوى كاملًا
        ↓
مراجعتك وردّك بـ "موافقة"
        ↓
النشر على Instagram + TikTok
```
