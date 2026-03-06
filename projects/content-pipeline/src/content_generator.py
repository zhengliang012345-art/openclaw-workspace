#!/usr/bin/env python3
"""
内容创作流水线 - 内容生成模块
根据热点生成文章内容
"""

import json
from datetime import datetime
from typing import Dict, List

class ContentGenerator:
    def __init__(self, config_path: str = "config/pipeline.json"):
        with open(config_path, 'r') as f:
            self.config = json.load(f)
    
    def generate_outline(self, topic: str, trends: List[Dict]) -> Dict:
        """生成文章大纲"""
        outline = {
            'topic': topic,
            'title_suggestions': [
                f"深度解读：{topic}",
                f"{topic} - 你必须知道的事",
                f"从{topic}看行业趋势"
            ],
            'sections': [
                {'heading': '引言', 'points': ['背景介绍', '为什么重要']},
                {'heading': '核心内容', 'points': ['关键发现', '数据分析']},
                {'heading': '行业影响', 'points': ['对相关领域的影响', '未来展望']},
                {'heading': '总结', 'points': ['要点回顾', '行动建议']}
            ],
            'references': [t['url'] for t in trends[:3]]
        }
        return outline
    
    def format_wechat(self, content: Dict) -> str:
        """格式化为微信公众号文章"""
        template = f"""# {content.get('title', '无标题')}

> 本文约 {len(content.get('body', ''))} 字，阅读时间 3 分钟

## 今日热点

{content.get('summary', '暂无摘要')}

## 详细内容

{content.get('body', '内容生成中...')}

---

**参考来源：**
{chr(10).join(['- ' + ref for ref in content.get('references', [])])}

---

*本文由 AI 辅助生成，仅供参考*
"""
        return template
    
    def format_twitter(self, content: Dict) -> str:
        """格式化为 Twitter/X 帖子（线程）"""
        tweets = []
        title = content.get('title', '热点分享')
        tweets.append(f"🧵 {title}\n\n关键要点：")
        
        points = content.get('key_points', ['要点 1', '要点 2', '要点 3'])[:3]
        for i, point in enumerate(points, 1):
            tweets.append(f"{i}/ {point}")
        
        tweets.append(f"\n了解更多：{content.get('references', [''])[0]}")
        return "\n\n".join(tweets)
    
    def format_markdown(self, content: Dict) -> str:
        """格式化为 Markdown 文档"""
        return f"""---
title: {content.get('title', 'Untitled')}
date: {datetime.now().strftime('%Y-%m-%d')}
category: AI News
---

# {content.get('title', 'Untitled')}

## Summary

{content.get('summary', '')}

## Content

{content.get('body', '')}

## References

{chr(10).join(['- [' + ref + '](' + ref + ')' for ref in content.get('references', [])])}
"""
    
    def create_draft(self, trend: Dict, format_type: str = "wechat") -> str:
        """根据热点创建草稿"""
        content = {
            'title': trend['title'],
            'summary': f"来自 {trend['source']} 的热门话题",
            'body': f"这是关于「{trend['title']}」的详细分析...",
            'key_points': [
                f"{trend['source']} 热度: {trend.get('score', '高')}",
                "相关讨论持续增长",
                "值得关注的趋势"
            ],
            'references': [trend['url']]
        }
        
        if format_type == "wechat":
            return self.format_wechat(content)
        elif format_type == "twitter":
            return self.format_twitter(content)
        else:
            return self.format_markdown(content)

if __name__ == "__main__":
    generator = ContentGenerator()
    
    # 测试生成
    test_trend = {
        'title': 'OpenAI 发布 GPT-5 预览版',
        'source': 'HackerNews',
        'url': 'https://example.com/news',
        'score': 500
    }
    
    print("=== 微信公众号格式 ===")
    print(generator.create_draft(test_trend, "wechat")[:500] + "...")
    print("\n=== Twitter 格式 ===")
    print(generator.create_draft(test_trend, "twitter"))
