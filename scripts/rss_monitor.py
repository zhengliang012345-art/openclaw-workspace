#!/usr/bin/env python3
"""
RSS 聚合监控脚本 - AI新闻聚合器
监控多个科技媒体的AI新闻RSS源
"""

import feedparser
import datetime
import time
import socket
import socks
import re
from urllib.parse import urljoin

# RSS源配置
RSS_SOURCES = {
    'TechCrunch': 'https://techcrunch.com/category/artificial-intelligence/feed/',
    'The Verge': 'https://www.theverge.com/ai-artificial-intelligence/rss/index.xml',
    'MIT Technology Review': 'https://www.technologyreview.com/feed/',
    'Wired AI': 'https://www.wired.com/tag/artificial-intelligence/feed',
}

# AI关键词，用于评估新闻相关性
AI_KEYWORDS = [
    'AI', 'artificial intelligence', 'machine learning', 'ML', 'deep learning',
    'neural network', 'OpenAI', 'ChatGPT', 'GPT', 'Claude', 'Anthropic',
    'Gemini', 'Google AI', 'Llama', 'Meta AI', 'Copilot', 'Midjourney',
    'Stable Diffusion', 'generative AI', 'LLM', 'large language model',
    'AGI', 'autonomous', 'robotics', 'computer vision', 'NLP',
    'natural language', 'chatbot', 'reinforcement learning', 'transformer'
]


def setup_socks5_proxy():
    """设置 SOCKS5 代理"""
    try:
        socks.set_default_proxy(socks.SOCKS5, "127.0.0.1", 40000)
        socket.socket = socks.socksocket
        return True
    except Exception as e:
        print(f"[警告] 设置代理失败: {e}")
        return False


def calculate_relevance_score(entry, source_name):
    """
    计算新闻的相关性/热度分数
    分数越高表示越重要
    """
    score = 0
    title = entry.get('title', '').lower()
    summary = entry.get('summary', '').lower()
    content = title + ' ' + summary
    
    # 关键词匹配加分
    for keyword in AI_KEYWORDS:
        if keyword.lower() in content:
            score += 10
            if keyword.lower() in title:
                score += 5  # 标题中出现权重更高
    
    # 来源权重
    source_weights = {
        'TechCrunch': 3,
        'The Verge': 3,
        'MIT Technology Review': 5,
        'Wired AI': 4,
    }
    score += source_weights.get(source_name, 1)
    
    # 时间新鲜度加分（越新分越高）
    published = get_published_date(entry)
    if published:
        hours_ago = (datetime.datetime.now() - published).total_seconds() / 3600
        if hours_ago < 1:
            score += 10
        elif hours_ago < 6:
            score += 5
        elif hours_ago < 12:
            score += 3
    
    return score


def get_published_date(entry):
    """从RSS条目获取发布时间"""
    published = None
    
    # 尝试不同的日期字段
    for field in ['published_parsed', 'updated_parsed', 'created_parsed']:
        if hasattr(entry, field) and getattr(entry, field):
            try:
                t = getattr(entry, field)
                if t:
                    published = datetime.datetime(*t[:6])
                    break
            except:
                continue
    
    # 尝试字符串日期
    if not published:
        for field in ['published', 'updated', 'created']:
            if hasattr(entry, field) and getattr(entry, field):
                try:
                    date_str = getattr(entry, field)
                    # 尝试解析常见日期格式
                    for fmt in ['%a, %d %b %Y %H:%M:%S %z', '%Y-%m-%dT%H:%M:%S%z', '%Y-%m-%dT%H:%M:%SZ']:
                        try:
                            published = datetime.datetime.strptime(date_str[:25], fmt)
                            break
                        except:
                            continue
                    if published:
                        break
                except:
                    continue
    
    return published


def parse_rss_feed(name, url):
    """解析单个RSS源"""
    results = []
    
    try:
        # 设置超时
        feed = feedparser.parse(url, request_headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.0.36'
        })
        
        if feed.bozo and hasattr(feed, 'bozo_exception'):
            # RSS解析警告，但不一定是错误
            pass
        
        if not feed.entries:
            return results
        
        # 获取24小时前的时间
        cutoff_time = datetime.datetime.now() - datetime.timedelta(hours=24)
        
        for entry in feed.entries:
            published = get_published_date(entry)
            
            # 只获取24小时内的新闻
            if published and published < cutoff_time:
                continue
            
            # 获取链接
            link = entry.get('link', '')
            if not link and hasattr(entry, 'id'):
                link = entry.id
            
            # 获取标题
            title = entry.get('title', '无标题')
            # 清理HTML标签
            title = re.sub(r'<[^>]+>', '', title)
            
            # 如果没有发布日期，使用当前时间
            if not published:
                published = datetime.datetime.now()
            
            score = calculate_relevance_score(entry, name)
            
            results.append({
                'source': name,
                'title': title.strip(),
                'url': link,
                'date': published,
                'score': score
            })
        
    except Exception as e:
        print(f"[错误] 解析 {name} 失败: {e}")
    
    return results


def fetch_all_news():
    """获取所有RSS源的新闻"""
    all_news = []
    
    for name, url in RSS_SOURCES.items():
        try:
            news = parse_rss_feed(name, url)
            all_news.extend(news)
            time.sleep(0.5)  # 避免请求过快
        except Exception as e:
            print(f"[错误] 获取 {name} 时出错: {e}")
    
    # 按分数降序排序
    all_news.sort(key=lambda x: x['score'], reverse=True)
    
    return all_news


def format_output(news_list):
    """格式化输出新闻列表"""
    if not news_list:
        print("\n📭 最近24小时内没有找到AI相关新闻\n")
        return
    
    print(f"\n🔥 找到 {len(news_list)} 条AI相关新闻\n")
    print("=" * 60)
    
    for news in news_list:
        date_str = news['date'].strftime('%Y-%m-%d')
        score_indicator = "🔥" if news['score'] >= 30 else "⭐" if news['score'] >= 20 else "📰"
        
        print(f"{score_indicator} [{news['source']}] {date_str} | {news['title']}")
        print(f"    {news['url']}")
        print()
    
    print("=" * 60)


def main():
    """主函数"""
    # 设置代理
    proxy_enabled = setup_socks5_proxy()
    if proxy_enabled:
        print("✅ SOCKS5 代理已启用 (127.0.0.1:40000)")
    else:
        print("⚠️ SOCKS5 代理未启用，使用直连")
    
    print("\n📡 正在获取AI新闻...\n")
    
    # 获取新闻
    news_list = fetch_all_news()
    
    # 输出结果
    format_output(news_list)


if __name__ == "__main__":
    main()
