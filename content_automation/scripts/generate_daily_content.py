#!/usr/bin/env python3
"""
أتمتة إنشاء المحتوى اليومي
Instagram + TikTok Carousels
"""

import os
import sys
import json
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from templates.content_bank import DAILY_CONTENT_BANK
from templates.carousel_templates import POSTPARTUM_BELLY_CAROUSEL
from scripts.send_email import send_content_for_approval


OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "daily")

POST_TYPE_LABELS = {
    "HOOK_CAROUSEL": "كروسال هوك — صدمة بصرية",
    "MISTAKE_CAROUSEL": "كروسال الأخطاء الشائعة",
    "QUICK_TIP_CAROUSEL": "تيب سريع",
    "STORY_CAROUSEL": "قصة شخصية",
    "PRODUCT_CAROUSEL": "تسليط الضوء على المنتج",
}


def render_slide(slide: dict, slide_index: int) -> str:
    lines = []
    lines.append(f"  ┌─ الشريحة {slide.get('slide', slide_index + 1)} "
                 f"[ {slide.get('role', '')} ] {'─' * 40}")
    lines.append(f"  │  العنوان الرئيسي:")
    lines.append(f"  │    {slide.get('headline', '')}")
    if slide.get("body"):
        lines.append(f"  │")
        lines.append(f"  │  النص:")
        for body_line in slide["body"].splitlines():
            lines.append(f"  │    {body_line}")
    if slide.get("design_note"):
        lines.append(f"  │")
        lines.append(f"  │  ملاحظة التصميم 🎨:")
        lines.append(f"  │    {slide['design_note']}")
    lines.append(f"  └{'─' * 55}")
    return "\n".join(lines)


def render_post(post: dict, post_number: int) -> str:
    lines = []
    label = POST_TYPE_LABELS.get(post["type"], post["type"])
    platforms = " + ".join(p.upper() for p in post.get("platforms", []))

    lines.append("=" * 60)
    lines.append(f"البوست {post_number} — {label}")
    lines.append(f"المنصة: {platforms}")
    lines.append("=" * 60)

    for i, slide in enumerate(post.get("slides", [])):
        lines.append(render_slide(slide, i))
        lines.append("")

    lines.append("─" * 60)
    lines.append("CAPTION:")
    lines.append(post.get("caption", ""))
    lines.append("")
    lines.append("HASHTAGS:")
    lines.append(post.get("hashtags", ""))
    lines.append("=" * 60)
    lines.append("")

    return "\n".join(lines)


def render_featured_carousel(carousel: dict) -> str:
    lines = []
    lines.append("╔" + "═" * 58 + "╗")
    lines.append("║        ⭐ الكروسال المميز — نموذج مفصّل               ║")
    lines.append("╚" + "═" * 58 + "╝")
    lines.append(f"الموضوع: {carousel['topic']}")
    lines.append(f"المنصة: {', '.join(carousel['platform'])}")
    lines.append("")

    for slide in carousel["slides"]:
        lines.append(f"{'▓' * 60}")
        lines.append(f"  الشريحة {slide['number']} — {slide['type']}")
        lines.append(f"{'▓' * 60}")

        copy = slide.get("copy", {})
        if copy.get("main_text") or copy.get("headline"):
            lines.append(f"  العنوان: {copy.get('main_text') or copy.get('headline')}")

        if copy.get("sub_text"):
            lines.append(f"  النص الفرعي: {copy['sub_text']}")

        if copy.get("points"):
            lines.append("  النقاط:")
            for p in copy["points"]:
                lines.append(f"    {p.get('icon', '')} {p['number']}. {p['text']}")

        if copy.get("closing_line"):
            lines.append(f"  الختام: {copy['closing_line']}")

        if copy.get("bullets"):
            lines.append("  القائمة:")
            for b in copy["bullets"]:
                lines.append(f"    {b}")

        if copy.get("cta"):
            lines.append(f"  الـ CTA: {copy['cta']}")

        visual = slide.get("visual_direction", {})
        if visual:
            lines.append("")
            lines.append("  التوجيه البصري 🎨:")
            lines.append(f"    الفكرة: {visual.get('concept', '')}")
            if visual.get("right_side"):
                r = visual["right_side"]
                lines.append(f"    ❌ الجانب الخاطئ: {r.get('outfit', '')}")
                lines.append(f"       التأثير: {r.get('effect', '')}")
            if visual.get("left_side"):
                lft = visual["left_side"]
                lines.append(f"    ✅ الجانب الصحيح: {lft.get('outfit', '')}")
                lines.append(f"       التأثير: {lft.get('effect', '')}")
            if visual.get("background"):
                lines.append(f"    الخلفية: {visual['background']}")
            if visual.get("accent_color"):
                lines.append(f"    لون التمييز: {visual['accent_color']}")
            if visual.get("cta_button"):
                lines.append(f"    زر الـ CTA: {visual['cta_button']}")

        lines.append("")

    caption = carousel.get("caption", {})
    lines.append("─" * 60)
    lines.append("CAPTION:")
    lines.append(caption.get("text", ""))
    lines.append("")
    lines.append("HASHTAGS:")
    lines.append("  " + "  ".join(caption.get("hashtags", [])))
    lines.append("")

    return "\n".join(lines)


def generate_daily_output(date_str: str = None) -> str:
    if not date_str:
        date_str = datetime.now().strftime("%Y-%m-%d")

    lines = []
    lines.append("=" * 60)
    lines.append(f"  محتوى اليوم — {date_str}")
    lines.append(f"  إنتاج: Instagram + TikTok Carousels")
    lines.append(f"  الموضوع: إخفاء الكرش بعد الولادة بالملابس")
    lines.append("=" * 60)
    lines.append("")

    lines.append(render_featured_carousel(POSTPARTUM_BELLY_CAROUSEL))
    lines.append("")
    lines.append("─" * 60)
    lines.append("  البوستات اليومية الإضافية (٥ بوستات)")
    lines.append("─" * 60)
    lines.append("")

    for i, post in enumerate(DAILY_CONTENT_BANK, start=1):
        lines.append(render_post(post, i))

    lines.append("=" * 60)
    lines.append(f"  تم توليد المحتوى: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    lines.append(f"  إجمالي البوستات: {len(DAILY_CONTENT_BANK) + 1}")
    lines.append("=" * 60)

    return "\n".join(lines)


def save_output(content: str, date_str: str) -> str:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    filename = f"content_{date_str}.txt"
    filepath = os.path.join(OUTPUT_DIR, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    return filepath


def save_json(date_str: str) -> str:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    filename = f"content_{date_str}.json"
    filepath = os.path.join(OUTPUT_DIR, filename)
    data = {
        "date": date_str,
        "generated_at": datetime.now().isoformat(),
        "featured_carousel": POSTPARTUM_BELLY_CAROUSEL,
        "daily_posts": DAILY_CONTENT_BANK,
    }
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return filepath


def main():
    date_str = datetime.now().strftime("%Y-%m-%d")
    if len(sys.argv) > 1:
        date_str = sys.argv[1]

    print(f"جاري توليد محتوى يوم {date_str}...")
    content = generate_daily_output(date_str)

    txt_path = save_output(content, date_str)
    json_path = save_json(date_str)

    print(content)
    print(f"\n✅ تم الحفظ:")
    print(f"   📄 نص: {txt_path}")
    print(f"   📊 JSON: {json_path}")

    print(f"\n{'─' * 60}")
    print("📧 جاري إرسال المحتوى للمراجعة عبر الإيميل...")
    sent = send_content_for_approval(content, date_str, txt_attachment_path=txt_path)
    if sent:
        print("⏳ في انتظار موافقتك — ردّي على الإيميل بـ 'موافقة' قبل النشر")
    else:
        print("⚠️  لم يُرسل الإيميل — تأكدي من إعداد متغيرات البيئة (انظري SETUP.md)")


if __name__ == "__main__":
    main()
