#!/usr/bin/env python3
"""
إرسال المحتوى اليومي بالإيميل قبل التأكيد على النشر
Gmail SMTP
"""

import os
import sys
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from config.email_config import (
    GMAIL_SENDER,
    GMAIL_APP_PASSWORD,
    RECIPIENT_EMAIL,
    SMTP_HOST,
    SMTP_PORT,
    SENDER_DISPLAY_NAME,
)


def _check_config() -> list[str]:
    errors = []
    if not GMAIL_SENDER:
        errors.append("GMAIL_SENDER غير محدد")
    if not GMAIL_APP_PASSWORD:
        errors.append("GMAIL_APP_PASSWORD غير محدد")
    if not RECIPIENT_EMAIL:
        errors.append("RECIPIENT_EMAIL غير محدد")
    return errors


def _build_html(posts_text: str, date_str: str, total_posts: int) -> str:
    escaped = posts_text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return f"""
<!DOCTYPE html>
<html dir="rtl" lang="ar">
<head>
  <meta charset="UTF-8">
  <style>
    body {{
      font-family: 'Segoe UI', Tahoma, Arial, sans-serif;
      background: #f9f6f2;
      margin: 0;
      padding: 20px;
      direction: rtl;
    }}
    .container {{
      max-width: 680px;
      margin: 0 auto;
      background: #fff;
      border-radius: 16px;
      overflow: hidden;
      box-shadow: 0 4px 24px rgba(0,0,0,0.08);
    }}
    .header {{
      background: linear-gradient(135deg, #C9A96E, #8B5E3C);
      color: #fff;
      padding: 32px 28px;
      text-align: center;
    }}
    .header h1 {{ margin: 0 0 6px; font-size: 22px; }}
    .header p  {{ margin: 0; opacity: 0.85; font-size: 14px; }}
    .meta {{
      background: #fdf8f3;
      padding: 16px 28px;
      border-bottom: 1px solid #f0e8dc;
      display: flex;
      gap: 24px;
      font-size: 13px;
      color: #7a6652;
    }}
    .meta span {{ font-weight: 600; color: #3d2b1f; }}
    .actions {{
      padding: 20px 28px;
      background: #fff;
      border-bottom: 2px dashed #f0e8dc;
      text-align: center;
    }}
    .btn-approve {{
      background: #2ecc71;
      color: #fff;
      border: none;
      padding: 12px 36px;
      border-radius: 50px;
      font-size: 15px;
      font-weight: 700;
      cursor: pointer;
      margin-left: 12px;
      text-decoration: none;
      display: inline-block;
    }}
    .btn-reject {{
      background: #e74c3c;
      color: #fff;
      border: none;
      padding: 12px 36px;
      border-radius: 50px;
      font-size: 15px;
      font-weight: 700;
      cursor: pointer;
      text-decoration: none;
      display: inline-block;
    }}
    .actions p {{ color: #999; font-size: 12px; margin: 8px 0 0; }}
    .content {{
      padding: 24px 28px;
    }}
    pre {{
      background: #f5f0ea;
      border: 1px solid #e5ddd0;
      border-radius: 10px;
      padding: 16px;
      font-size: 12px;
      line-height: 1.7;
      overflow-x: auto;
      white-space: pre-wrap;
      word-break: break-word;
      font-family: 'Courier New', monospace;
      color: #2c2c2c;
      direction: rtl;
      text-align: right;
    }}
    .footer {{
      background: #3d2b1f;
      color: #c9a96e;
      text-align: center;
      padding: 14px;
      font-size: 12px;
    }}
  </style>
</head>
<body>
<div class="container">
  <div class="header">
    <h1>📱 محتوى اليوم جاهز للمراجعة</h1>
    <p>تاريخ النشر المقترح: {date_str}</p>
  </div>

  <div class="meta">
    <div>📅 التاريخ: <span>{date_str}</span></div>
    <div>📊 إجمالي البوستات: <span>{total_posts}</span></div>
    <div>🎯 المنصات: <span>Instagram + TikTok</span></div>
  </div>

  <div class="actions">
    <p style="font-size:14px; color:#3d2b1f; font-weight:600; margin-bottom:12px;">
      راجعي المحتوى أدناه ثم اختاري:
    </p>
    <a class="btn-approve" href="mailto:3usinesss@gmail.com?subject=✅ موافقة على نشر {date_str}&body=موافقة على النشر">
      ✅ موافقة على النشر
    </a>
    <a class="btn-reject" href="mailto:3usinesss@gmail.com?subject=❌ تعديل محتوى {date_str}&body=أريد التعديل على: ">
      ✏️ طلب تعديل
    </a>
    <p>أو ردّي على هذا الإيميل بـ "موافقة" أو "تعديل"</p>
  </div>

  <div class="content">
    <pre>{escaped}</pre>
  </div>

  <div class="footer">
    Content Automation 🤖 — {datetime.now().strftime('%Y-%m-%d %H:%M')}
  </div>
</div>
</body>
</html>
"""


def send_content_for_approval(
    posts_text: str,
    date_str: str,
    txt_attachment_path: str = None,
) -> bool:
    """
    ترسل المحتوى اليومي بالإيميل للمراجعة قبل النشر.
    تُعيد True إذا نجح الإرسال، False إذا فشل.
    """
    errors = _check_config()
    if errors:
        print("⚠️  أخطاء في إعدادات الإيميل:")
        for e in errors:
            print(f"   • {e}")
        return False

    total_posts = posts_text.count("البوست ")
    subject = f"📱 محتوى {date_str} جاهز للمراجعة — {total_posts} بوست"

    msg = MIMEMultipart("alternative")
    msg["From"]    = f"{SENDER_DISPLAY_NAME} <{GMAIL_SENDER}>"
    msg["To"]      = RECIPIENT_EMAIL
    msg["Subject"] = subject

    # Plain text fallback
    plain = (
        f"محتوى يوم {date_str} جاهز للمراجعة\n"
        f"إجمالي البوستات: {total_posts}\n\n"
        f"{'-' * 60}\n\n"
        f"{posts_text}\n\n"
        f"ردّي بـ 'موافقة' أو 'تعديل'\n"
    )
    msg.attach(MIMEText(plain, "plain", "utf-8"))
    msg.attach(MIMEText(_build_html(posts_text, date_str, total_posts), "html", "utf-8"))

    # إرفاق ملف النص إذا كان موجودًا
    if txt_attachment_path and os.path.exists(txt_attachment_path):
        with open(txt_attachment_path, "rb") as f:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(f.read())
        encoders.encode_base64(part)
        filename = os.path.basename(txt_attachment_path)
        part.add_header("Content-Disposition", f'attachment; filename="{filename}"')
        msg.attach(part)

    try:
        print(f"📧 جاري الإرسال إلى {RECIPIENT_EMAIL}...")
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.ehlo()
            server.starttls()
            server.login(GMAIL_SENDER, GMAIL_APP_PASSWORD)
            server.sendmail(GMAIL_SENDER, RECIPIENT_EMAIL, msg.as_string())
        print(f"✅ تم الإرسال بنجاح إلى {RECIPIENT_EMAIL}")
        return True
    except smtplib.SMTPAuthenticationError:
        print("❌ خطأ في المصادقة — تأكدي أن GMAIL_APP_PASSWORD صحيح")
        print("   راجعي: myaccount.google.com/apppasswords")
    except smtplib.SMTPException as e:
        print(f"❌ خطأ SMTP: {e}")
    except Exception as e:
        print(f"❌ خطأ غير متوقع: {e}")

    return False


if __name__ == "__main__":
    sample = "هذا اختبار — محتوى يوم " + datetime.now().strftime("%Y-%m-%d")
    send_content_for_approval(sample, datetime.now().strftime("%Y-%m-%d"))
