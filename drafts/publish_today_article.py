#!/usr/bin/env python3
"""
发布今日AI新闻文章到微信公众号草稿箱
"""

import sys
import os

# 添加项目路径
sys.path.insert(0, '/root/.openclaw/workspace/projects/content-pipeline/src')

from wechat_api import WeChatAPI

# 文章内容（微信公众号优化排版 HTML 格式）
ARTICLE_CONTENT = """<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">当五角大楼的橄榄枝递到面前，Anthropic选择拒绝，OpenAI选择接受。一场关于AI伦理与商业利益的战争，正在硅谷悄然升级。而用户，正在用脚投票。</p>

<p style="font-size:15px;font-weight:bold;margin:30px 0 15px 0;color:#c41e3a;">一、五角大楼的"二选一"</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">时间倒回一周前。美国国防部（在特朗普政府时期更名为"战争部"）向AI公司抛出了橄榄枝——一份价值数亿美元的军事合同，条件是：提供AI技术的无限制访问权限，用于"任何合法用途"。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">Anthropic的回应很明确：NO。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">这家由OpenAI前研究副总裁Dario Amodei创立的公司，坚持要求五角大楼书面承诺：不得将AI用于国内大规模监控，不得研发完全自主武器系统。双方谈判破裂。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">几乎在同一时间，OpenAI宣布与五角大楼达成协议。CEO Sam Altman在X平台高调官宣，称合同中已加入"与Anthropic相同的安全保障措施"。</p>

<p style="background:#fffacd;padding:15px;margin:25px 0;border-left:4px solid #ffd700;font-size:15px;line-height:2;">"这种说辞是赤裸裸的谎言。"</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">Anthropic CEO Dario Amodei在内部备忘录中如此评价。他直指Altman"把自己包装成和平缔造者和交易撮合者"，而实际上"OpenAI接受国防部订单的真正原因是安抚员工，而我们真正关心的是防止滥用"。</p>

<p style="font-size:15px;font-weight:bold;margin:30px 0 15px 0;color:#008b8b;">二、合同里的"魔鬼细节"</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">表面看，两家公司都提到了"安全保障"。但细节 reveals everything。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">Anthropic要求的是明确的红线：禁止大规模监控、禁止自主武器。OpenAI的合同表述是"所有合法用途"——而这个"合法"的边界，会随着法律变化而改变。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">TechCrunch的报道指出：今天的非法行为，明天可能被合法化。OpenAI的合同为未来的政策变动留下了后门。</p>

<p style="background:#f8f9fa;border:1px solid #dee2e6;padding:15px;margin:20px 0;font-size:14px;color:#666;"><strong>关键分歧点：</strong>Anthropic要求"不得用于"的具体禁令 vs OpenAI接受"所有合法用途"的弹性条款</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">更具讽刺意味的是，就在Anthropic被五角大楼列为"供应链风险"数小时后，美军中央司令部在对伊朗的重大空袭行动中，仍在使用Claude系统进行情报分析和目标识别。</p>

<p style="font-size:15px;font-weight:bold;margin:30px 0 15px 0;color:#6b5b95;">三、人才正在"逃离"OpenAI</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">军事合同的争议，只是OpenAI内部动荡的冰山一角。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">3月初，OpenAI后训练负责人、GPT-5系列核心推手Max Schwarzer宣布离职，加入Anthropic。她在离职声明中坦言："许多我欣赏的同僚已经在Anthropic了。"</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">这是一条正在成形的"人才迁徙线"：</p>

<p style="font-size:15px;line-height:2;margin:0 0 10px 0;color:#333;">• OpenAI联合创始人、ChatGPT"对话能力"缔造者John Schulman → Anthropic</p>
<p style="font-size:15px;line-height:2;margin:0 0 10px 0;color:#333;">• 超级对齐团队负责人Jan Leike → Anthropic</p>
<p style="font-size:15px;line-height:2;margin:0 0 10px 0;color:#333;">• OpenAI联合创始人Durk Kingma → Anthropic</p>
<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">• 后训练副总裁Max Schwarzer → Anthropic</p>

<p style="background:#fffacd;padding:15px;margin:25px 0;border-left:4px solid #ffd700;font-size:15px;line-height:2;">"OpenAI正处于战略转型的关键时期，它要变成一个具有全球影响力、深度嵌入商业与政府体系的AI平台型巨头。"</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">InfoQ的分析指出，OpenAI的研发重心正在从"让AI更聪明"转向"让AI更值得信任"——这里的"信任"，更多指向商业落地的"可控、可靠、可规模化"，而非科研意义上的安全对齐。</p>

<p style="font-size:15px;font-weight:bold;margin:30px 0 15px 0;color:#2e8b57;">四、用户正在用脚投票</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">市场给出了最直接的回应。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">Sensor Tower数据显示，OpenAI与五角大楼合作消息公布后，ChatGPT在美国市场的卸载量环比暴涨<span style="background:#fff3cd;padding:2px 4px;">295%</span>——这远超过去30天日均9%的正常卸载率。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">与此同时，Claude却迎来了用户激增。过去一周，Claude免费用户数量增长超60%，连续多日登顶美国App Store免费榜。Anthropic在声明中表示："过去一周Claude需求激增，我们正努力恢复服务。"</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">但激增的用户也带来了技术压力。3月2日，Claude在10小时内连续发生4次全球性故障，Downdetector平台收录了近2000条用户报错。这是Anthropic成立以来最严重的服务中断事件。</p>

<p style="background:#f8f9fa;border:1px solid #dee2e6;padding:15px;margin:20px 0;font-size:14px;color:#666;"><strong>数据对比：</strong>ChatGPT卸载量 +295% vs Claude用户量 +60% | Claude App Store排名 #1 vs ChatGPT #2</p>

<p style="font-size:15px;font-weight:bold;margin:30px 0 15px 0;color:#cd853f;">五、AI公司的"价值观抉择"</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">这场冲突的本质，是AI公司面临的一道选择题：商业扩张 vs 伦理底线。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">Anthropic选择了后者。即便被五角大楼列为"供应链风险"，即便面临政府报复性打压，Dario Amodei仍表示"无论战争部如何威胁或施压，都不会改变我们的立场"。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">OpenAI选择了前者。从签下五角大楼订单，到计划推出取代GitHub的代码托管平台，OpenAI正在从"模型提供商"向"开发者工具生态"扩张，目标是成为"深度嵌入商业与政府体系的AI平台型巨头"。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">两种路径，没有绝对的对错。但用户的选择说明了一切：当AI开始与军事机器深度捆绑，公众的不安正在转化为实际的抵制行动。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">这或许预示着AI行业的一个转折点——在技术竞赛之外，"价值观"正在成为用户选择的决定性因素。</p>

<p style="background:#f0f8ff;border:1px dashed #4a90d9;padding:20px;margin:30px 0;text-align:center;font-size:15px;color:#4a90d9;">💬 你会因为一家AI公司与军方合作而停止使用它的产品吗？欢迎在评论区分享你的看法。</p>

<p style="font-size:13px;color:#999;margin-top:40px;padding-top:20px;border-top:1px solid #eee;"><strong>信息来源：</strong><br/>
• TechCrunch - Anthropic CEO calls OpenAI's messaging around military deal 'straight up lies'<br/>
• InfoQ - GPT-5核心推手闪电跳槽，Anthropic CEO高调炫耀员工留存碾压OpenAI<br/>
• InfoQ - 10小时连崩4次、Claude疯狂宕机<br/>
• Sensor Tower - ChatGPT卸载量数据<br/>
• Anthropic官方声明及CEO内部备忘录</p>"""

def main():
    print("=" * 60)
    print("🚀 发布AI伦理之战文章到微信公众号草稿箱")
    print("=" * 60)
    
    # 创建 API 实例
    api = WeChatAPI(
        config_path="/root/.openclaw/workspace/projects/content-pipeline/config/automation.json"
    )
    
    # 检查配置
    if not api.is_configured():
        print("❌ 微信公众号未配置")
        return False
    
    # 获取 access_token
    access_token = api.get_access_token()
    if not access_token:
        print("❌ 获取 access_token 失败")
        return False
    
    # 上传封面图
    print("\n📤 上传封面图...")
    cover_path = "/root/.openclaw/workspace/output/cover_2026-03-05.png"
    thumb_media_id = None
    if os.path.exists(cover_path):
        thumb_media_id = api.upload_image(cover_path)
        if not thumb_media_id:
            print("⚠️ 封面上传失败，继续创建草稿（无封面）")
    else:
        print(f"⚠️ 封面文件不存在: {cover_path}")
    
    # 创建草稿
    print("\n📝 创建草稿...")
    draft = api.add_draft(
        title="Anthropic硬刚五角大楼遭报复，OpenAI被指撒谎，ChatGPT卸载量暴涨295%",
        content=ARTICLE_CONTENT,
        thumb_media_id=thumb_media_id,
        author="",
        digest='Anthropic CEO直指OpenAI"赤裸裸的谎言"，GPT-5核心推手跳槽，ChatGPT卸载量暴涨295%，用户正在用脚投票。',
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
