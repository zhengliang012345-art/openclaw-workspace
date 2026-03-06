#!/usr/bin/env python3
"""
内容创作流水线 - 热点监控模块
监控多个数据源，发现热门话题
"""

import json
import requests
import feedparser
from datetime import datetime, timedelta
from typing import List, Dict
import os

class TrendMonitor:
    def __init__(self, config_path: str = "config/pipeline.json"):
        with open(config_path, 'r') as f:
            self.config = json.load(f)
        self.proxy = {
            'http': 'socks5://127.0.0.1:40000',
            'https': 'socks5://127.0.0.1:40000'
        }
    
    def fetch_hackernews(self, query: str = "AI", limit: int = 10) -> List[Dict]:
        """从 Hacker News 获取热门文章"""
        url = f"https://hn.algolia.com/api/v1/search"
        params = {
            "query": query,
            "hitsPerPage": limit,
            "minPoints": 50,
            "sort": "byDate"
        }
        try:
            response = requests.get(url, params=params, proxies=self.proxy, timeout=15)
            data = response.json()
            articles = []
            for hit in data.get('hits', []):
                articles.append({
                    'title': hit.get('title', ''),
                    'url': hit.get('url', f"https://news.ycombinator.com/item?id={hit.get('objectID')}"),
                    'score': hit.get('points', 0),
                    'source': 'HackerNews',
                    'date': datetime.fromtimestamp(hit.get('created_at_i', 0)).strftime('%Y-%m-%d')
                })
            return articles
        except Exception as e:
            print(f"Error fetching HN: {e}")
            return []
    
    def fetch_reddit(self, subreddit: str = "artificial", limit: int = 10) -> List[Dict]:
        """从 Reddit 获取热门帖子"""
        url = f"https://www.reddit.com/r/{subreddit}/hot.json"
        headers = {"User-Agent": "Mozilla/5.0"}
        try:
            response = requests.get(url, headers=headers, proxies=self.proxy, timeout=15)
            data = response.json()
            posts = []
            for post in data.get('data', {}).get('children', [])[:limit]:
                p = post['data']
                posts.append({
                    'title': p.get('title', ''),
                    'url': f"https://reddit.com{p.get('permalink', '')}",
                    'score': p.get('score', 0),
                    'source': f"Reddit/r/{subreddit}",
                    'date': datetime.now().strftime('%Y-%m-%d')
                })
            return posts
        except Exception as e:
            print(f"Error fetching Reddit: {e}")
            return []
    
    def fetch_rss(self, feed_url: str) -> List[Dict]:
        """从 RSS 源获取文章"""
        try:
            response = requests.get(feed_url, proxies=self.proxy, timeout=15)
            feed = feedparser.parse(response.content)
            articles = []
            for entry in feed.entries[:5]:
                articles.append({
                    'title': entry.get('title', ''),
                    'url': entry.get('link', ''),
                    'source': feed.feed.get('title', 'RSS'),
                    'date': datetime.now().strftime('%Y-%m-%d')
                })
            return articles
        except Exception as e:
            print(f"Error fetching RSS {feed_url}: {e}")
            return []
    
    def get_all_trends(self) -> List[Dict]:
        """获取所有数据源的热点"""
        all_trends = []
        
        # Hacker News
        if self.config['sources']['hackernews']['enabled']:
            for tag in self.config['sources']['hackernews']['tags'][:3]:
                trends = self.fetch_hackernews(tag, limit=5)
                all_trends.extend(trends)
        
        # Reddit
        if self.config['sources']['reddit']['enabled']:
            for subreddit in self.config['sources']['reddit']['subreddits'][:2]:
                trends = self.fetch_reddit(subreddit)
                all_trends.extend(trends)
        
        # RSS
        if self.config['sources']['rss']['enabled']:
            for feed_url in self.config['sources']['rss']['feeds']:
                trends = self.fetch_rss(feed_url)
                all_trends.extend(trends)
        
        # 去重并按分数排序
        seen = set()
        unique_trends = []
        for t in sorted(all_trends, key=lambda x: x.get('score', 0), reverse=True):
            key = t['title'][:50]
            if key not in seen:
                seen.add(key)
                unique_trends.append(t)
        
        return unique_trends[:20]

if __name__ == "__main__":
    monitor = TrendMonitor()
    trends = monitor.get_all_trends()
    print(f"找到 {len(trends)} 个热点话题")
    for i, t in enumerate(trends[:5], 1):
        print(f"{i}. [{t['source']}] {t['title'][:60]}... ({t.get('score', 'N/A')} 分)")
