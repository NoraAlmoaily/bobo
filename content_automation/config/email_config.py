"""
إعدادات الإيميل — Gmail SMTP
ضعي بيانات حسابك في متغيرات البيئة أو في الملف .env
"""

import os

# ─── بيانات Gmail ───────────────────────────────────────────
GMAIL_SENDER      = os.environ.get("GMAIL_SENDER", "")      # إيميل المُرسِل
GMAIL_APP_PASSWORD = os.environ.get("GMAIL_APP_PASSWORD", "") # App Password من Google

# ─── المُستلِم ───────────────────────────────────────────────
RECIPIENT_EMAIL   = os.environ.get("RECIPIENT_EMAIL", "3usinesss@gmail.com")

# ─── إعدادات SMTP ────────────────────────────────────────────
SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587

# ─── اسم المُرسِل الظاهر ─────────────────────────────────────
SENDER_DISPLAY_NAME = "Content Automation 🤖"
