#!/usr/bin/env python3
import urllib.request
import urllib.parse
import json
import re
from html.parser import HTMLParser

# 使用代理
proxy_handler = urllib.request.ProxyHandler({
    'http': 'socks5://127.0.0.1:40000',
    'https': 'socks5://127.0.0.1:40000'
})
opener = urllib.request.build_opener(proxy_handler)
urllib.request.install_opener(opener)

def search_bing_news(query):
    """Search Bing News"""
    encoded_query = urllib.parse.quote(query)
    url = f"https://www.bing.com/news/search?q={encoded_query}"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
    }
    
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            html = response.read().decode('utf-8', errors='ignore')
            return html
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    query = "OpenAI Anthropic AI news March 2026"
    result = search_bing_news(query)
    print(result[:5000])
