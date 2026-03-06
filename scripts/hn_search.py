#!/usr/bin/env python3
"""
AI News Search using Hacker News Algolia API
Alternative to Brave Search API (which is blocked)
"""
import urllib.request
import json
import datetime

def search_ai_news(query="OpenAI Anthropic Google AI", num_results=10):
    """Search AI news using Hacker News Algolia API"""
    
    # URL encode the query
    encoded_query = urllib.parse.quote(query)
    url = f"https://hn.algolia.com/api/v1/search?query={encoded_query}&tags=story&hitsPerPage={num_results}"
    
    # Set up proxy
    proxy_handler = urllib.request.ProxyHandler({
        'http': 'socks5://127.0.0.1:40000',
        'https': 'socks5://127.0.0.1:40000'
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
                    'comments': hit.get('num_comments', 0)
                })
            return results
    except Exception as e:
        print(f"Error: {e}")
        return []

if __name__ == "__main__":
    import sys
    query = sys.argv[1] if len(sys.argv) > 1 else "OpenAI Anthropic Google AI"
    results = search_ai_news(query)
    for r in results:
        print(f"[{r['points']}\u2191] {r['date']} | {r['title']}")
        print(f"    {r['url']}")
        print()
