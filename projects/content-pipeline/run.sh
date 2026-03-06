#!/bin/bash
# 内容创作流水线 - 快捷命令
# 使用: ./run.sh <command> [options]

cd "$(dirname "$0")"
source venv/bin/activate 2>/dev/null || true

case "$1" in
    "trends")
        echo "🔍 获取热点话题..."
        python main.py trends
        ;;
    "generate"|"gen")
        if [ -z "$2" ]; then
            echo "使用: ./run.sh generate <热点编号>"
            echo "示例: ./run.sh generate 1"
            exit 1
        fi
        echo "🤖 生成第 $2 个热点的文章..."
        python main.py prepare "$2"
        echo ""
        echo "💡 现在可以使用内置 AI 生成文章"
        ;;
    "publish"|"pub")
        echo "📤 发布到飞书格式..."
        python main.py publish
        ;;
    "draft")
        echo "📝 创建微信草稿（不自动发布）..."
        python auto_workflow.py draft --index "${2:-1}"
        ;;
    "send"|"wechat")
        echo "📢 发布到微信公众号..."
        python auto_workflow.py publish --index "${2:-1}"
        ;;
    "auto")
        echo "🚀 全自动流程（热点→文章→飞书→微信草稿）..."
        python auto_workflow.py run --index "${2:-1}"
        ;;
    "status"|"check")
        echo "🔍 检查系统配置..."
        python auto_workflow.py check
        ;;
    "test-wechat")
        echo "📱 测试微信 API 连接..."
        python src/wechat_api.py test
        ;;
    "history")
        echo "📚 查看微信发布历史..."
        python src/wechat_api.py history
        ;;
    *)
        echo "🚀 内容创作流水线 v3.0"
        echo ""
        echo "用法: ./run.sh <command> [options]"
        echo ""
        echo "Commands:"
        echo "  trends              获取热点话题"
        echo "  generate <n>        生成第 n 个热点的文章"
        echo "  publish             发布到飞书格式"
        echo "  draft [n]           创建微信草稿（不发布）"
        echo "  send [n]            发布到微信公众号"
        echo "  auto [n]            全自动流程"
        echo "  status              检查系统配置"
        echo "  test-wechat         测试微信 API"
        echo "  history             查看发布历史"
        echo ""
        echo "Examples:"
        echo "  ./run.sh trends              # 查看热点"
        echo "  ./run.sh generate 1          # 生成第1个热点文章"
        echo "  ./run.sh auto                # 全自动流程"
        echo "  ./run.sh draft 2             # 为第2个热点创建微信草稿"
        echo "  ./run.sh send 1              # 发布第1个热点的文章"
        ;;
esac
