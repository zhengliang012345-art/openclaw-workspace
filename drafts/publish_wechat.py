#!/usr/bin/env python3
"""
发布美伊冲突文章到微信公众号草稿箱
"""

import sys
import os
import json

# 添加项目路径
sys.path.insert(0, '/root/.openclaw/workspace/projects/content-pipeline/src')

from wechat_api import WeChatPublisher

# 文章配置
ARTICLE_CONFIG = {
    "title": "美伊冲突：风暴眼中的中东危局",
    "author": "",
    "thumb_image": "/root/.openclaw/workspace/drafts/us-iran-war-2026-cover.png",
    "source_url": ""
}

# 文章内容（HTML 格式）
ARTICLE_CONTENT = """<p>2026年2月28日，中东。</p>

<p>当全世界还在关注其他热点时，一声巨响打破了德黑兰的宁静。以色列和美国联手对伊朗发动了代号为"咆哮之狮"的大规模军事打击，伊朗最高领袖哈梅内伊在袭击中身亡。</p>

<p>一场可能改变中东格局的战争，就此爆发。</p>

<h2>突袭：2026年2月28日发生了什么</h2>

<p>伊朗时间9时50分（北京时间14时20分），德黑兰上空传来剧烈爆炸声。</p>

<p>以色列国防部长卡茨宣布以军已展开行动。几乎同一时间，美国空军与海军加入打击，目标是伊朗首都德黑兰、核设施以及导弹发射基地。</p>

<p>这不是一次简单的空袭。美以两国动用了精确制导武器，瞄准的是伊朗的核计划核心——福尔多、纳坦兹和伊斯法罕三处核设施，以及存放导弹的地下基地。</p>

<p><strong>特朗普在社交媒体上的表态直言不讳：</strong>"我们的行动给伊朗人民推翻统治者的机会。"</p>

<h2>伊朗的反应：最猛烈的回击</h2>

<p>面对袭击，伊朗没有沉默。</p>

<p>3月1日，伊朗伊斯兰革命卫队展开代号为"真实承诺4"的多轮反击行动。目标？中东地区27个美国军事基地、以色列军队总司令部，以及美军"林肯"号航母战斗群。</p>

<p><strong>导弹如暴雨般落下。</strong></p>

<p>卡塔尔乌代德空军基地遭到袭击，这个美军在中东的重要据点陷入火海。伊朗媒体公布的战果显示：反击已造成3名美军人员死亡，数百人受伤。560名美军士兵伤亡的数字，让这场冲突的代价变得清晰而沉重。</p>

<p>伊朗外长阿拉格齐表态："伊朗不会屈服，我们将战斗到底。"</p>

<h2>战火为何燃起</h2>

<p>美以此番动手，目标明确：</p>

<p><strong>第一，摧毁伊朗核计划。</strong>美国称已彻底摧毁伊朗核设施，但各方情报对破坏程度存在分歧。</p>

<p><strong>第二，削弱伊朗导弹能力。</strong>弹道导弹是伊朗威慑以色列和美军的主要手段。</p>

<p><strong>第三，政权更迭。</strong>特朗普的表态暗示，美以不仅仅是军事打击，更想让伊朗改朝换代。</p>

<p>但这真的是终点吗？</p>

<h2>三种可能的结局</h2>

<p>冲突发展至今，中东危局面临三种剧本：</p>

<p><strong>剧本一：伊朗全面投降</strong><br/>
伊朗接受美以条件，放弃核武器开发，摧毁导弹产业，政权接受改造。但这在伊朗国内几乎不可能被接受。</p>

<p><strong>剧本二：重回谈判桌</strong><br/>
在国际社会斡旋下，双方停火，重启核问题谈判。这是代价最小的选择，但需要各方都有退让的意愿。</p>

<p><strong>剧本三：长期战争</strong><br/>
最悲观的剧本。伊朗持续反击，美以扩大打击，冲突蔓延至整个中东。石油价格飙升，全球经济受冲击，难民危机爆发。</p>

<p><strong>目前看来，第三种可能性正在上升。</strong></p>

<h2>这场战争意味着什么</h2>

<p>2026年的美伊冲突，不仅仅是一场地区战争。</p>

<p>它标志着美国中东政策的彻底转向——从"极限施压"到直接军事打击。它也暴露了以色列和伊朗之间不可调和的矛盾：一个视对方为生存威胁，一个誓言要将对方从地图上抹去。</p>

<p>更重要的是，这场冲突可能引发连锁反应。</p>

<p>黎巴嫩真主党、也门胡塞武装、伊拉克什叶派民兵——伊朗的代理人网络已经启动。霍尔木兹海峡，全球石油运输的咽喉要道，随时可能被封锁。</p>

<p><strong>世界正站在一个危险的十字路口。</strong></p>

<h2>结语</h2>

<p>中东的硝烟仍在弥漫。</p>

<p>40小时的激战，560名美军伤亡，1位最高领袖陨落——数字背后是无数家庭的破碎和一个地区的不确定性。</p>

<p>这场战争会如何收场？没有人确切知道。</p>

<p>但可以确定的是：和平，正在远离这片土地。</p>

<hr/>

<p><strong>信息来源：</strong></p>
<ul>
<li>新华网《以美打击伊朗时间线》</li>
<li>人民网国际频道</li>
<li>中新网《战火升级！烈度或超"12日战争"》</li>
<li>日本经济新闻《美伊冲突的三种前景》</li>
<li>Institute for the Study of War (ISW)</li>
</ul>

<hr/>

<p>你怎么看？</p>

<p>美以对伊朗的军事打击是"正义之举"还是"侵略战争"？</p>

<p>欢迎在评论区留下你的观点</p>"""

def main():
    print("=" * 60)
    print("🚀 发布美伊冲突文章到微信公众号")
    print("=" * 60)
    
    # 创建发布器
    publisher = WeChatPublisher(
        config_path="/root/.openclaw/workspace/projects/content-pipeline/config/automation.json"
    )
    
    # 发布文章（仅创建草稿）
    success, message = publisher.publish_article(
        title=ARTICLE_CONFIG["title"],
        content=ARTICLE_CONTENT,
        thumb_image_path=ARTICLE_CONFIG["thumb_image"],
        author=ARTICLE_CONFIG["author"],
        content_source_url=ARTICLE_CONFIG["source_url"],
        auto_publish=False  # 仅创建草稿，不自动发布
    )
    
    print("\n" + "=" * 60)
    if success:
        print("✅ 文章已成功保存到公众号草稿箱！")
    else:
        print("❌ 发布失败")
    print("=" * 60)
    print(f"结果: {message}")
    
    return success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
