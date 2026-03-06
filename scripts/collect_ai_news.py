#!/usr/bin/env python3
"""
AI News Collector - 每日AI新闻收集器
使用 Hacker News Algolia API 获取最新AI新闻
"""
import urllib.request
import urllib.parse
import json
import datetime
import os

# 代理设置
PROXY = 'socks5://127.0.0.1:40000'

def hn_search(query, num_results=15):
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
                    'author': hit.get('author', 'unknown')
                })
            return results
    except Exception as e:
        print(f"Error searching HN: {e}")
        return []

def load_sent_news():
    """Load already sent news from memory"""
    sent_file = '/root/.openclaw/workspace/memory/ai-news-sent.json'
    if os.path.exists(sent_file):
        with open(sent_file, 'r') as f:
            return json.load(f)
    return {'lastUpdated': datetime.date.today().isoformat(), 'sentNews': []}

def save_sent_news(data):
    """Save sent news to memory"""
    sent_file = '/root/.openclaw/workspace/memory/ai-news-sent.json'
    os.makedirs(os.path.dirname(sent_file), exist_ok=True)
    with open(sent_file, 'w') as f:
        json.dump(data, f, indent=2)

def collect_ai_news():
    """Collect AI news from multiple sources"""
    today = datetime.date.today().isoformat()
    
    # Search queries
    queries = [
        "OpenAI ChatGPT",
        "Anthropic Claude",
        "Google Gemini AI",
        "AI artificial intelligence 2026",
    ]
    
    all_news = []
    seen_titles = set()
    
    for query in queries:
        print(f"Searching: {query}...")
        results = hn_search(query, num_results=10)
        for item in results:
            # Filter for recent news (last 7 days)
            item_date = datetime.datetime.strptime(item['date'], '%Y-%m-%d').date()
            days_old = (datetime.date.today() - item_date).days
            
            if days_old <= 7 and item['title'] not in seen_titles:
                all_news.append(item)
                seen_titles.add(item['title'])
    
    # Sort by points (popularity)
    all_news.sort(key=lambda x: x['points'], reverse=True)
    
    return all_news

def format_news_report(news_items, sent_news):
    """Format news into a report"""
    today = datetime.date.today().isoformat()
    
    report = f"""# 🤖 AI Daily News - {today}

> 数据来源: Hacker News | 更新时间: {datetime.datetime.now().strftime('%H:%M')}

---

"""
    
    new_count = 0
    for item in news_items[:15]:  # Top 15 news
        # Check if already sent
        if item['title'] in sent_news.get('sentNews', []):
            continue
        
        new_count += 1
        hn_link = f"https://news.ycombinator.com/item?id={item['url'].split('/')[-1]}" if 'news.ycombinator.com' in item['url'] else item['url']
        
        report += f"""### 📰 {item['title']}

- 🔗 原文: {item['url']}
- 📊 HN热度: {item['points']} 👍 | 💬 {item['comments']} 评论
- 📅 发布: {item['date']}

---

"""
        # Add to sent list
        sent_news['sentNews'].append(item['title'])
    
    if new_count == 0:
        report += "*今天暂无新的AI热点新闻*\n"
    
    # Update sent news file
    sent_news['lastUpdated'] = today
    save_sent_news(sent_news)
    
    return report

def main():
    """Main function"""
    print("🤖 AI News Collector Starting...")
    print(f"Date: {datetime.date.today().isoformat()}")
    
    # Load sent news
    sent_data = load_sent_news()
    print(f"Loaded {len(sent_data.get('sentNews', []))} previously sent items")
    
    # Collect news
    print("\nCollecting news from Hacker News...")
    news = collect_ai_news()
    print(f"Found {len(news)} total items")
    
    # Format report
    report = format_news_report(news, sent_data)
    
    # Save report
    report_file = f"/root/.openclaw/workspace/memory/ai-news-{datetime.date.today().isoformat()}.md"
    with open(report_file, 'w') as f:
        f.write(report)
    
    print(f"\n✅ Report saved to: {report_file}")
    print("\n" + "="*50)
    print(report)

if __name__ == "__main__":
    main()
