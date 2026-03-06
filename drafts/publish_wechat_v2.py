#!/usr/bin/env python3
"""
发布美伊冲突文章到微信公众号草稿箱（优化排版版）
"""

import sys
import os
import json

# 添加项目路径
sys.path.insert(0, '/root/.openclaw/workspace/projects/content-pipeline/src')

from wechat_api import WeChatAPI

# 文章内容（优化排版 HTML 格式）
ARTICLE_CONTENT = """<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">2026年2月28日，中东。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">当全世界还在关注其他热点时，一声巨响打破了德黑兰的宁静。以色列和美国联手对伊朗发动了代号为"咆哮之狮"的大规模军事打击，伊朗最高领袖哈梅内伊在袭击中身亡。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">一场可能改变中东格局的战争，就此爆发。</p>

<hr style="border:none;border-top:2px solid #eee;margin:35px 0;"/>

<h2 style="font-size:16px;font-weight:bold;margin:30px 0 15px 0;color:#333;background:#f5f5f5;padding:10px;border-left:4px solid #e74c3c;">📰 事件回顾：2026年2月28日发生了什么</h2>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">伊朗时间9时50分（北京时间14时20分），德黑兰上空传来剧烈爆炸声。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">以色列国防部长卡茨宣布以军已展开行动。几乎同一时间，美国空军与海军加入打击，目标是伊朗首都德黑兰、核设施以及导弹发射基地。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">这不是一次简单的空袭。美以两国动用了精确制导武器，瞄准的是伊朗的核计划核心——福尔多、纳坦兹和伊斯法罕三处核设施，以及存放导弹的地下基地。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;padding:15px;background:#fff3cd;border-radius:8px;border-left:4px solid #ffc107;"><strong>"我们的行动给伊朗人民推翻统治者的机会。"</strong>——特朗普在社交媒体上的表态直言不讳</p>

<hr style="border:none;border-top:2px solid #eee;margin:35px 0;"/>

<h2 style="font-size:16px;font-weight:bold;margin:30px 0 15px 0;color:#333;background:#f5f5f5;padding:10px;border-left:4px solid #e74c3c;">💥 伊朗的回击：最猛烈的反击</h2>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">面对袭击，伊朗没有沉默。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">3月1日，伊朗伊斯兰革命卫队展开代号为"真实承诺4"的多轮反击行动。目标？中东地区<strong>27个美国军事基地</strong>、以色列军队总司令部，以及美军"林肯"号航母战斗群。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;padding:15px;background:#f8d7da;border-radius:8px;border-left:4px solid #dc3545;"><strong>导弹如暴雨般落下。</strong></p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">卡塔尔乌代德空军基地遭到袭击，这个美军在中东的重要据点陷入火海。伊朗媒体公布的战果显示：反击已造成<strong>3名美军人员死亡</strong>，数百人受伤。<strong>560名美军士兵伤亡</strong>的数字，让这场冲突的代价变得清晰而沉重。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;padding:15px;background:#d1ecf1;border-radius:8px;border-left:4px solid #17a2b8;"><strong>"伊朗不会屈服，我们将战斗到底。"</strong>——伊朗外长阿拉格齐</p>

<hr style="border:none;border-top:2px solid #eee;margin:35px 0;"/>

<h2 style="font-size:16px;font-weight:bold;margin:30px 0 15px 0;color:#333;background:#f5f5f5;padding:10px;border-left:4px solid #9b59b6;">🔴 冲突核心：战火为何燃起</h2>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">美以此番动手，目标明确：</p>

<div style="margin:25px 0;padding:20px;background:#f8f9fa;border-radius:10px;">
<p style="font-size:15px;line-height:2;margin:0 0 15px 0;color:#333;">🎯 <strong style="color:#e74c3c;">第一，摧毁伊朗核计划</strong></p>
<p style="font-size:14px;line-height:1.8;margin:0 0 20px 15px;color:#555;">美国称已彻底摧毁伊朗核设施，但各方情报对破坏程度存在分歧。</p>

<p style="font-size:15px;line-height:2;margin:0 0 15px 0;color:#333;">🚀 <strong style="color:#e74c3c;">第二，削弱伊朗导弹能力</strong></p>
<p style="font-size:14px;line-height:1.8;margin:0 0 20px 15px;color:#555;">弹道导弹是伊朗威慑以色列和美军的主要手段。</p>

<p style="font-size:15px;line-height:2;margin:0 0 15px 0;color:#333;">👑 <strong style="color:#e74c3c;">第三，政权更迭</strong></p>
<p style="font-size:14px;line-height:1.8;margin:0 0 0 15px;color:#555;">特朗普的表态暗示，美以不仅仅是军事打击，更想让伊朗改朝换代。</p>
</div>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">但这真的是终点吗？</p>

<hr style="border:none;border-top:2px solid #eee;margin:35px 0;"/>

<h2 style="font-size:16px;font-weight:bold;margin:30px 0 15px 0;color:#333;background:#f5f5f5;padding:10px;border-left:4px solid #3498db;">📊 三种可能的结局</h2>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">冲突发展至今，中东危局面临三种剧本：</p>

<p style="font-size:15px;line-height:2;margin:0 0 15px 0;color:#333;"><strong>剧本一：伊朗全面投降</strong></p>
<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#555;">伊朗接受美以条件，放弃核武器开发，摧毁导弹产业，政权接受改造。但这在伊朗国内几乎不可能被接受。</p>

<p style="font-size:15px;line-height:2;margin:0 0 15px 0;color:#333;"><strong>剧本二：重回谈判桌</strong></p>
<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#555;">在国际社会斡旋下，双方停火，重启核问题谈判。这是代价最小的选择，但需要各方都有退让的意愿。</p>

<p style="font-size:15px;line-height:2;margin:0 0 15px 0;color:#333;"><strong>剧本三：长期战争</strong></p>
<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#555;">最悲观的剧本。伊朗持续反击，美以扩大打击，冲突蔓延至整个中东。石油价格飙升，全球经济受冲击，难民危机爆发。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;padding:15px;background:#f8d7da;border-radius:8px;border-left:4px solid #dc3545;"><strong>目前看来，第三种可能性正在上升。</strong></p>

<hr style="border:none;border-top:2px solid #eee;margin:35px 0;"/>

<h2 style="font-size:16px;font-weight:bold;margin:30px 0 15px 0;color:#333;background:#f5f5f5;padding:10px;border-left:4px solid #9b59b6;">💡 深层分析：这场战争意味着什么</h2>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">2026年的美伊冲突，不仅仅是一场地区战争。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">它标志着美国中东政策的彻底转向——从"极限施压"到直接军事打击。它也暴露了以色列和伊朗之间不可调和的矛盾：一个视对方为生存威胁，一个誓言要将对方从地图上抹去。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">更重要的是，这场冲突可能引发连锁反应。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">黎巴嫩真主党、也门胡塞武装、伊拉克什叶派民兵——伊朗的代理人网络已经启动。霍尔木兹海峡，全球石油运输的咽喉要道，随时可能被封锁。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;padding:15px;background:#fff3cd;border-radius:8px;border-left:4px solid #ffc107;"><strong>世界正站在一个危险的十字路口。</strong></p>

<hr style="border:none;border-top:2px solid #eee;margin:35px 0;"/>

<h2 style="font-size:16px;font-weight:bold;margin:30px 0 15px 0;color:#333;background:#f5f5f5;padding:10px;border-left:4px solid #2ecc71;">📝 结语</h2>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">中东的硝烟仍在弥漫。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">40小时的激战，560名美军伤亡，1位最高领袖陨落——数字背后是无数家庭的破碎和一个地区的不确定性。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">这场战争会如何收场？没有人确切知道。</p>

<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">但可以确定的是：和平，正在远离这片土地。</p>

<hr style="border:none;border-top:1px solid #eee;margin:30px 0;"/>

<p style="font-size:13px;line-height:1.8;margin:0 0 10px 0;color:#999;text-align:center;"><strong>信息来源：</strong>新华网 / 人民网 / 中新网 / 日本经济新闻 / ISW</p>

<hr style="border:none;border-top:1px solid #eee;margin:30px 0;"/>

<p style="font-size:16px;line-height:2;margin:0 0 15px 0;color:#1a1a1a;text-align:center;font-weight:bold;">📌 你怎么看？</p>

<p style="font-size:15px;line-height:2;margin:0 0 25px 0;color:#333;text-align:center;">美以对伊朗的军事打击是"正义之举"还是"侵略战争"？</p>

<p style="font-size:15px;line-height:2;margin:0 0 25px 0;color:#333;text-align:center;">欢迎在评论区留下你的观点 👇</p>"""

def main():
    print("=" * 60)
    print("🚀 发布美伊冲突文章到微信公众号（优化排版版）")
    print("=" * 60)
    
    # 创建 API 实例
    api = WeChatAPI(
        config_path="/root/.openclaw/workspace/projects/content-pipeline/config/automation.json"
    )
    
    # 先删除旧的草稿，然后创建新的
    # 获取 access_token
    access_token = api.get_access_token()
    if not access_token:
        print("❌ 获取 access_token 失败")
        return False
    
    # 上传封面图
    print("\n📤 上传封面图...")
    thumb_media_id = api.upload_image("/root/.openclaw/workspace/drafts/us-iran-war-2026-cover.png")
    if not thumb_media_id:
        print("⚠️ 封面上传失败，继续创建草稿（无封面）")
    
    # 创建草稿
    print("\n📝 创建草稿...")
    draft = api.add_draft(
        title="美伊冲突：风暴眼中的中东危局",
        content=ARTICLE_CONTENT,
        thumb_media_id=thumb_media_id,
        author="",
        digest='2026年2月28日，美以联手对伊朗发动代号"咆哮之狮"的大规模军事打击，伊朗最高领袖身亡，一场改变中东格局的战争就此爆发。',
        content_source_url=""
    )
    
    if draft:
        print("\n" + "=" * 60)
        print("✅ 草稿创建成功！（优化排版版）")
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
