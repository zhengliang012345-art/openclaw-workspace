#!/usr/bin/env python3
"""
发布测试文章到微信公众号草稿箱
"""

import sys
sys.path.insert(0, '/root/.openclaw/workspace/projects/content-pipeline/src')

from wechat_api import WeChatAPI

# 文章内容（移除外部container，保留内联样式）
ARTICLE_CONTENT = """<div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.8; color: #333;">

<h1 style="font-size: 22px; color: #1a1a1a; margin-bottom: 15px; line-height: 1.4; border-bottom: 3px solid #FF6B35; padding-bottom: 15px;">阿里千问负责人林俊旸离职：开源大模型的时代转折？</h1>

<p style="color: #888; font-size: 14px; margin-bottom: 25px;">📅 2026年3月5日 | ⏱️ 阅读约 5 分钟</p>

<div style="background: linear-gradient(135deg, #fff8f5 0%, #fff 100%); border-left: 4px solid #FF6B35; padding: 20px; margin: 25px 0; border-radius: 0 8px 8px 0;">
<p style="margin: 0; color: #555; font-weight: 500;">📢 重磅消息：阿里正式批准通义千问大模型负责人林俊旸离职，CTO周靖人将接管千问团队。原Google Gemini团队核心成员周浩确认加盟阿里巴巴。这一人事变动在AI圈引发轩然大波。</p>
</div>

<h2 style="font-size: 18px; color: #222; margin-top: 30px; margin-bottom: 15px; padding-left: 12px; border-left: 4px solid #FF6B35;">核心事件：林俊旸离职，高管回应"无关政治斗争"</h2>

<p style="margin-bottom: 18px; font-size: 15px;">今日，阿里内部正式确认：通义千问（Qwen）大模型团队负责人<strong>林俊旸（Meng Li）已获批准离职</strong>。这位带领Qwen团队打造出全球最受欢迎开源大模型之一的领军人物，即将告别阿里巴巴。</p>

<p style="margin-bottom: 18px; font-size: 15px;">值得注意的是，阿里高层明确回应：林俊旸的离职<strong>"无关政治斗争"</strong>，而是个人职业规划的选择。但这一消息仍在AI圈引发刷屏式讨论。</p>

<div style="background: #f8f9fa; border-radius: 8px; padding: 20px 25px; margin: 25px 0;">
<p style="margin: 0; padding-left: 30px; color: #555; font-style: italic;">Qwen开源时代要变了吗？这是许多人心中最大的疑问。</p>
</div>

<h2 style="font-size: 18px; color: #222; margin-top: 30px; margin-bottom: 15px; padding-left: 12px; border-left: 4px solid #FF6B35;">谁将接棒？CTO周靖人 + 前Gemini核心周浩</h2>

<p style="margin-bottom: 18px; font-size: 15px;">根据最新消息，<strong>阿里巴巴CTO周靖人将直接接管千问团队</strong>。这意味着通义千问将直接向集团最高技术决策层汇报，战略地位进一步上升。</p>

<p style="margin-bottom: 18px; font-size: 15px;">更重磅的消息是：<strong>原Google Gemini团队核心成员周浩已确认加盟阿里巴巴</strong>。周浩在Gemini项目中担任重要角色，其加入无疑将为阿里的AI战略注入新的血液和技术视野。</p>

<h2 style="font-size: 18px; color: #222; margin-top: 30px; margin-bottom: 15px; padding-left: 12px; border-left: 4px solid #FF6B35;">市场反应与行业影响</h2>

<p style="margin-bottom: 12px; font-size: 15px;">• <strong>开源社区担忧：</strong>Qwen系列模型在Hugging Face等平台拥有极高下载量，林俊旸的离职让开源支持者担心项目后续发展</p>
<p style="margin-bottom: 12px; font-size: 15px;">• <strong>人才流动加速：</strong>从林俊旸到可能的下一段旅程，大模型人才正在全球范围内重新配置</p>
<p style="margin-bottom: 18px; font-size: 15px;">• <strong>竞争格局重塑：</strong>国内大模型"百模大战"进入下半场，技术领导者变动或将影响战局</p>

<h2 style="font-size: 18px; color: #222; margin-top: 30px; margin-bottom: 15px; padding-left: 12px; border-left: 4px solid #FF6B35;">展望未来：中国开源大模型何去何从？</h2>

<p style="margin-bottom: 18px; font-size: 15px;">林俊旸的离职是一个标志性事件。作为Qwen开源战略的核心推动者，他带领团队在开源社区建立了强大的影响力。Qwen2.5等模型的发布，让阿里在全球开源大模型领域占据重要地位。</p>

<p style="margin-bottom: 18px; font-size: 15px;">在新的领导架构下，通义千问能否延续开源精神、保持技术领先？这将是接下来行业关注的焦点。</p>

<div style="background: #f8f9fa; border-radius: 8px; padding: 20px 25px; margin: 25px 0;">
<p style="margin: 0; padding-left: 30px; color: #555; font-style: italic;">开源大模型的竞争，从来不止是技术的竞争，更是生态、人才和战略的综合较量。</p>
</div>

<div style="background: linear-gradient(135deg, #FF6B35 0%, #F7931E 100%); color: white; padding: 25px; border-radius: 12px; text-align: center; margin-top: 30px;">
<h3 style="margin: 0 0 10px 0; font-size: 16px;">💡 你怎么看？</h3>
<p style="margin: 0; opacity: 0.95; font-size: 14px;">林俊旸离职后，Qwen的开源战略会改变吗？<br/>欢迎在评论区留言讨论！</p>
</div>

<hr style="border: none; border-top: 1px solid #eee; margin: 40px 0 20px 0;" />
<p style="text-align: center; color: #888; font-size: 13px;">📰 本文素材来自量子位、InfoQ等权威科技媒体</p>

</div>
"""

def main():
    print("=" * 60)
    print("🚀 发布测试文章到微信公众号草稿箱")
    print("=" * 60)
    
    api = WeChatAPI(
        config_path="/root/.openclaw/workspace/projects/content-pipeline/config/automation.json"
    )
    
    if not api.is_configured():
        print("❌ 微信公众号未配置")
        return False
    
    access_token = api.get_access_token()
    if not access_token:
        print("❌ 获取 access_token 失败")
        return False
    
    # 上传封面图
    print("\n📤 上传封面图...")
    cover_path = "/root/.openclaw/workspace/memory/cover_2026-03-05.png"
    thumb_media_id = api.upload_image(cover_path)
    if not thumb_media_id:
        print("⚠️ 封面上传失败，继续创建草稿（无封面）")
    
    # 创建草稿
    print("\n📝 创建草稿...")
    draft = api.add_draft(
        title="阿里千问负责人林俊旸离职：开源大模型的时代转折？",
        content=ARTICLE_CONTENT,
        thumb_media_id=thumb_media_id,
        author="",
        digest='阿里正式批准通义千问负责人林俊旸离职，CTO周靖人接管团队，原Gemini核心周浩加盟。这一人事变动引发AI圈热议。',
        content_source_url=""
    )
    
    if draft:
        print("\n" + "=" * 60)
        print("✅ 草稿创建成功！")
        print("=" * 60)
        print(f"草稿ID: {draft['media_id']}")
        print(f"\n请登录公众号后台查看草稿箱")
        return True
    else:
        print("\n❌ 草稿创建失败")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
