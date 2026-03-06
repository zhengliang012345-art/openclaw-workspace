#!/usr/bin/env python3
"""
AI News Collector Enhanced - 增强版AI新闻收集器
整合多源：Hacker News + 中文AI媒体RSS
"""
import urllib.request
import urllib.parse
import json
import datetime
import os
import sys
import feedparser
import socks
import socket
from typing import List, Dict

# 代理设置
PROXY = 'socks5://127.0.0.1:40000'

# 扩展的RSS源配置 - 中文AI媒体
RSS_SOURCES = {
    # 国际科技媒体
    'TechCrunch AI': 'https://techcrunch.com/category/artificial-intelligence/feed/',
    'The Verge AI': 'https://www.theverge.com/ai-artificial-intelligence/rss/index.xml',
    
    # 中文AI媒体
    '机器之心': 'https://www.jiqizhixin.com/rss',
    '量子位': 'https://www.qbitai.com/rss',
    'PaperWeekly': 'https://www.paperweekly.me/rss',
    'AI科技评论': 'https://www.leiphone.com/rss/ai',
    '新智元': 'https://www.ailab.cn/rss',
    'InfoQ AI': 'https://www.infoq.cn/feed/ai',
}

# AI关键词（中英文）
AI_KEYWORDS = [
    # 英文
    'AI', 'artificial intelligence', 'machine learning', 'ML', 'deep learning',
    'neural network', 'OpenAI', 'ChatGPT', 'GPT', 'Claude', 'Anthropic',
    'Gemini', 'Google AI', 'Llama', 'Meta AI', 'Copilot', 'Midjourney',
    'Stable Diffusion', 'generative AI', 'LLM', 'large language model',
    'AGI', 'autonomous', 'computer vision', 'NLP', 'chatbot',
    # 中文
    '人工智能', '大模型', 'ChatGPT', '生成式AI', '机器学习', '深度学习',
    '神经网络', '自然语言处理', '计算机视觉', '强化学习', 'AGI',
    'OpenAI', 'Anthropic', 'Claude', 'Gemini', 'Llama', 'GPT',
    '算法', '论文', '模型', '训练', '推理', 'Transformer'
]

def setup_proxy():
    """设置SOCKS5代理"""
    try:
        socks.set_default_proxy(socks.SOCKS5, "127.0.0.1", 40000)
        socket.socket = socks.socksocket
        return True
    except:
        return False

def hn_search(query, num_results=10):
    """Search Hacker News using Algolia API"""
    encoded_query = urllib.parse.quote(query)
    url = f"https://hn.algolia.com/api/v1/search?query={encoded_query}&tags=story&hitsPerPage={num_results}"
    
    proxy_handler = urllib.request.ProxyHandler({
        'http': PROXY,
        'https': PROXY
    })
    opener = urllib.request.build_opener(proxy_handler)
    
    req = urllib.request.Request(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    })
    
    try:
        with opener.open(req, timeout=20) as response:
            data = json.loads(response.read().decode('utf-8'))
            results = []
            for hit in data.get('hits', []):
                created = datetime.datetime.fromtimestamp(hit['created_at_i'])
                results.append({
                    'title': hit['title'],
                    'url': hit.get('url', f"https://news.ycombinator.com/item?id={hit['objectID']}"),
                    'points': hit['points'],
                    'date': created.strftime('%Y-%m-%d'),
                    'comments': hit.get('num_comments', 0),
                    'source': 'Hacker News',
                    'type': 'hn'
                })
            return results
    except Exception as e:
        print(f"HN搜索失败: {e}")
        return []

def parse_rss_feed(name: str, url: str) -> List[Dict]:
    """解析RSS源"""
    results = []
    
    try:
        feed = feedparser.parse(url, request_headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
        if not feed.entries:
            return results
        
        # 获取48小时内的新闻
        cutoff_time = datetime.datetime.now() - datetime.timedelta(hours=48)
        
        for entry in feed.entries[:15]:  # 每源最多取15条
            # 获取发布时间
            published = None
            if hasattr(entry, 'published_parsed') and entry.published_parsed:
                published = datetime.datetime(*entry.published_parsed[:6])
            elif hasattr(entry, 'published') and entry.published:
                try:
                    published = datetime.datetime.strptime(
                        entry.published[:25], '%a, %d %b %Y %H:%M:%S'
                    )
                except:
                    published = datetime.datetime.now()
            
            if not published:
                published = datetime.datetime.now()
            
            # 只取48小时内的新闻
            if published < cutoff_time:
                continue
            
            title = entry.get('title', '无标题')
            link = entry.get('link', '')
            
            # 计算相关性分数
            score = calculate_relevance(title)
            
            results.append({
                'title': title,
                'url': link,
                'date': published.strftime('%Y-%m-%d'),
                'source': name,
                'type': 'rss',
                'score': score
            })
        
    except Exception as e:
        print(f"RSS解析失败 {name}: {e}")
    
    return results

def calculate_relevance(title: str) -> int:
    """计算标题与AI的相关性分数"""
    score = 0
    title_lower = title.lower()
    
    for keyword in AI_KEYWORDS:
        if keyword.lower() in title_lower:
            score += 10
    
    return score

def load_sent_news():
    """加载已发送的新闻"""
    sent_file = '/root/.openclaw/workspace/memory/ai-news-sent.json'
    if os.path.exists(sent_file):
        with open(sent_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {'lastUpdated': datetime.date.today().isoformat(), 'sentNews': []}

def save_sent_news(data):
    """保存已发送的新闻"""
    sent_file = '/root/.openclaw/workspace/memory/ai-news-sent.json'
    os.makedirs(os.path.dirname(sent_file), exist_ok=True)
    with open(sent_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def collect_all_news() -> List[Dict]:
    """收集所有来源的新闻"""
    all_news = []
    seen_titles = set()
    
    print("🔍 开始收集AI新闻...\n")
    
    # 1. Hacker News
    print("📡 从 Hacker News 获取...")
    hn_queries = ["OpenAI", "Anthropic Claude", "Google Gemini", "AI artificial intelligence"]
    for query in hn_queries:
        results = hn_search(query, num_results=8)
        for item in results:
            # 只取7天内的新闻
            item_date = datetime.datetime.strptime(item['date'], '%Y-%m-%d').date()
            days_old = (datetime.date.today() - item_date).days
            if days_old <= 7 and item['title'] not in seen_titles:
                all_news.append(item)
                seen_titles.add(item['title'])
        print(f"  ✓ {query}: {len(results)} 条")
    
    # 2. RSS源
    print("\n📡 从 RSS 源获取...")
    for name, url in RSS_SOURCES.items():
        try:
            results = parse_rss_feed(name, url)
            new_count = 0
            for item in results:
                if item['title'] not in seen_titles:
                    all_news.append(item)
                    seen_titles.add(item['title'])
                    new_count += 1
            print(f"  ✓ {name}: {new_count} 条")
        except Exception as e:
            print(f"  ✗ {name}: 失败 ({str(e)[:30]})")
    
    # 按热度排序 (HN按points, RSS按score)
    all_news.sort(key=lambda x: x.get('points', 0) + x.get('score', 0), reverse=True)
    
    return all_news

def format_report(news_items: List[Dict], sent_data: Dict) -> str:
    """格式化新闻报告"""
    today = datetime.date.today().isoformat()
    now = datetime.datetime.now().strftime('%H:%M')
    
    # 分类统计
    hn_count = sum(1 for n in news_items if n.get('type') == 'hn')
    rss_count = sum(1 for n in news_items if n.get('type') == 'rss')
    
    report = f"""# 🤖 AI Daily News - {today}

> 数据来源: Hacker News + {len(RSS_SOURCES)}个RSS源 | 更新时间: {now}
> 共采集 {len(news_items)} 条（HN: {hn_count} | RSS: {rss_count}）

---

"""
    
    new_count = 0
    sent_list = sent_data.get('sentNews', [])
    
    for item in news_items[:20]:  # 最多显示20条
        # 去重检查
        if item['title'] in sent_list:
            continue
        
        new_count += 1
        sent_list.append(item['title'])
        
        # 来源标签
        source_tag = "🔥 HN" if item.get('type') == 'hn' else f"📰 {item['source']}"
        
        # 热度显示
        if 'points' in item:
            heat = f"{item['points']} 👍"
        else:
            heat = f"相关度: {item.get('score', 0)}"
        
        report += f"""### 📰 {item['title']}

- 🔗 原文: {item['url']}
- 📊 {source_tag} | {heat}
- 📅 发布: {item['date']}

---

"""
    
    if new_count == 0:
        report += "*今天暂无新的AI热点新闻*\n"
    else:
        report += f"\n✅ 共 {new_count} 条新新闻\n"
    
    # 更新已发送记录
    sent_data['sentNews'] = sent_list[-100:]  # 只保留最近100条
    sent_data['lastUpdated'] = today
    save_sent_news(sent_data)
    
    return report, new_count

def main():
    """主函数"""
    print("="*60)
    print("🤖 AI News Collector Enhanced")
    print("="*60)
    print(f"日期: {datetime.date.today().isoformat()}\n")
    
    # 设置代理
    if setup_proxy():
        print("✅ SOCKS5代理已启用\n")
    
    # 加载已发送记录
    sent_data = load_sent_news()
    print(f"📋 已加载 {len(sent_data.get('sentNews', []))} 条历史记录\n")
    
    # 收集新闻
    all_news = collect_all_news()
    print(f"\n📊 共收集到 {len(all_news)} 条新闻")
    
    # 格式化报告
    report, new_count = format_report(all_news, sent_data)
    
    # 保存报告
    report_file = f"/root/.openclaw/workspace/memory/ai-news-{datetime.date.today().isoformat()}.md"
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"\n✅ 报告已保存: {report_file}")
    print(f"📰 新新闻: {new_count} 条")
    print("\n" + "="*60)
    print(report)
    
    return new_count

if __name__ == "__main__":
    count = main()
    sys.exit(0 if count >= 0 else 1)
