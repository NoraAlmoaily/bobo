#!/bin/bash
# تشغيل أتمتة المحتوى اليومي
# الاستخدام: bash run_daily.sh [YYYY-MM-DD]

DATE=${1:-$(date +%Y-%m-%d)}
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "======================================"
echo "  بدء توليد المحتوى ليوم: $DATE"
echo "======================================"

python3 "$SCRIPT_DIR/generate_daily_content.py" "$DATE"

echo ""
echo "✅ اكتمل توليد المحتوى اليومي"
