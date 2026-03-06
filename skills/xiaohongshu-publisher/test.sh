#!/bin/bash
# 小红书发布测试脚本

cd "$(dirname "$0")"

echo "🧪 测试小红书发布器"
echo "===================="

# 测试1：内容适配
echo -e "\n📋 测试1：内容适配"
python3 scripts/content_adapter.py

# 测试2：图片处理
echo -e "\n🖼️  测试2：图片处理"
python3 scripts/image_processor.py

# 测试3：完整发布流程（需要文章文件）
echo -e "\n📤 测试3：发布器"
echo "使用方式："
echo "  ./test.sh publish article.json cover.png"
echo "  ./test.sh history"

if [ "$1" == "publish" ] && [ -n "$2" ] && [ -n "$3" ]; then
    python3 scripts/xhs_publisher.py publish "$2" "$3"
elif [ "$1" == "history" ]; then
    python3 scripts/xhs_publisher.py history
fi
