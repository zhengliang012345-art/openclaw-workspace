#!/usr/bin/env python3
"""
小红书内容适配器
将公众号内容转换为小红书格式
"""

import re
import json
from typing import Dict, List, Tuple

class XHSContentAdapter:
    """小红书内容适配器"""
    
    # 小红书标签库
    HASHTAG_LIBRARY = {
        "AI": ["#AI", "#人工智能", "#科技改变生活", "#ChatGPT", "#OpenAI"],
        "tech": ["#科技", "#数码", "#互联网", "#极客", "#黑科技"],
        "business": ["#商业思维", "#创业", "#投资", "#财经", "#职场"],
        "news": ["#热点", "#新闻", "#今日话题", "#深度思考", "#社会百态"],
    }
    
    def __init__(self):
        self.emoji_list = ["💡", "🚀", "🔥", "💥", "⭐", "📌", "📝", "🎯", "💪", "👀"]
    
    def adapt_title(self, wechat_title: str) -> str:
        """
        改写标题为小红书风格
        
        规则：
        1. 加emoji前缀
        2. 更口语化
        3. 保留核心冲突
        4. 控制在20字以内
        """
        # 移除原标题的特殊字符
        title = re.sub(r'[^一-龥a-zA-Z0-9]', '', wechat_title)
        
        # 添加emoji
        emoji = self.emoji_list[hash(title) % len(self.emoji_list)]
        
        # 如果标题太长，精简
        if len(title) > 18:
            # 提取关键信息
            if "，" in wechat_title:
                parts = wechat_title.split("，")
                title = parts[0] + "！" + (parts[1][:8] if len(parts) > 1 else "")
        
        return f"{emoji} {title}"
    
    def adapt_content(self, wechat_content: str, max_length: int = 800) -> str:
        """
        改写正文为小红书风格
        
        规则：
        1. 提取核心要点
        2. 分段清晰（每段2-3行）
        3. 加emoji点缀
        4. 控制字数在300-800字
        """
        # 移除HTML标签
        text = re.sub(r'<[^>]+>', '', wechat_content)
        
        # 提取核心句子（按句号、感叹号分割）
        sentences = re.split(r'[。！?]', text)
        sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
        
        # 选取最重要的5-8句
        selected = sentences[:8] if len(sentences) > 8 else sentences
        
        # 构建小红书格式
        sections = []
        
        # 导语
        sections.append(f"{self.emoji_list[0]} 事件速览")
        sections.append(selected[0] if selected else "")
        sections.append("")
        
        # 核心要点
        if len(selected) > 1:
            sections.append(f"{self.emoji_list[1]} 核心看点")
            for i, sent in enumerate(selected[1:4], 1):
                sections.append(f"▪️ {sent}")
            sections.append("")
        
        # 深度观点
        if len(selected) > 4:
            sections.append(f"{self.emoji_list[2]} 我的看法")
            sections.append(" ".join(selected[4:6]))
            sections.append("")
        
        # 互动结尾
        sections.append(f"{self.emoji_list[3]} 你怎么看？")
        sections.append("评论区聊聊👇")
        
        result = "\n".join(sections)
        
        # 控制字数
        if len(result) > max_length:
            result = result[:max_length-3] + "..."
        
        return result
    
    def generate_hashtags(self, content: str, title: str) -> List[str]:
        """
        生成小红书标签
        
        规则：
        1. 根据内容关键词匹配
        2. 选择3-5个最相关的标签
        3. 包含1-2个热门大标签
        """
        text = (content + " " + title).lower()
        
        matched_tags = []
        
        # 关键词匹配
        if any(word in text for word in ["ai", "人工智能", "chatgpt", "openai"]):
            matched_tags.extend(self.HASHTAG_LIBRARY["AI"][:2])
        
        if any(word in text for word in ["科技", "tech", "互联网"]):
            matched_tags.extend(self.HASHTAG_LIBRARY["tech"][:2])
        
        if any(word in text for word in ["商业", "business", "创业", "投资"]):
            matched_tags.extend(self.HASHTAG_LIBRARY["business"][:1])
        
        # 默认添加热点标签
        matched_tags.append("#热点")
        matched_tags.append("#今日话题")
        
        # 去重并限制数量
        unique_tags = list(dict.fromkeys(matched_tags))[:5]
        
        return unique_tags
    
    def adapt(self, wechat_article: Dict) -> Dict:
        """
        完整适配流程
        
        Args:
            wechat_article: {
                "title": "公众号标题",
                "content": "公众号正文（HTML）",
                "source_url": "原文链接"
            }
        
        Returns:
            xhs_article: {
                "title": "小红书标题",
                "content": "小红书正文",
                "hashtags": ["#标签1", "#标签2"],
                "topic": "相关话题"
            }
        """
        title = self.adapt_title(wechat_article.get("title", ""))
        content = self.adapt_content(wechat_article.get("content", ""))
        hashtags = self.generate_hashtags(content, wechat_article.get("title", ""))
        
        return {
            "title": title,
            "content": content,
            "hashtags": hashtags,
            "topic": self._detect_topic(wechat_article.get("title", ""))
        }
    
    def _detect_topic(self, title: str) -> str:
        """检测相关话题"""
        title_lower = title.lower()
        
        topic_map = {
            "ai": "人工智能",
            "科技": "科技数码",
            "商业": "商业财经",
            "新闻": "社会新闻",
        }
        
        for key, topic in topic_map.items():
            if key in title_lower:
                return topic
        
        return "科技数码"  # 默认话题


if __name__ == "__main__":
    # 测试
    adapter = XHSContentAdapter()
    
    test_article = {
        "title": "Anthropic硬刚五角大楼，OpenAI罕见倒戈",
        "content": "2026年2月27日，一场前所未有的AI冷战在华盛顿爆发。特朗普政府宣布停止使用Anthropic的所有产品...",
        "source_url": "https://techcrunch.com/..."
    }
    
    result = adapter.adapt(test_article)
    
    print("小红书适配结果：\n")
    print(f"标题：{result['title']}\n")
    print(f"正文：\n{result['content']}\n")
    print(f"标签：{' '.join(result['hashtags'])}\n")
    print(f"话题：{result['topic']}")
