#!/usr/bin/env python3
"""
TikTok 热门视频链接获取工具
支持多种方式获取热门视频链接
"""

import json
import os
import re
import subprocess
import sys
from typing import List, Dict
from urllib.parse import urljoin, urlparse

class TikTokLinkExtractor:
    """TikTok 视频链接提取器"""
    
    def __init__(self, output_dir: str = "./tiktok_data"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def extract_from_url(self, page_url: str) -> List[str]:
        """
        从 TikTok 页面 URL 提取视频链接
        使用 agent-browser 访问页面并提取链接
        """
        print(f"🔍 正在访问页面: {page_url}")
        
        # 使用 agent-browser 访问并提取页面内容
        cmd = [
            "agent-browser", "navigate",
            "--url", page_url,
            "--wait", "8"
        ]
        
        try:
            result = subprocess.run(
                cmd, 
                capture_output=True, 
                text=True, 
                timeout=60
            )
            
            if result.returncode != 0:
                print(f"❌ 访问失败: {result.stderr}")
                return []
            
            # 从输出中提取 TikTok 视频链接
            content = result.stdout + result.stderr
            video_links = self._extract_video_links(content)
            
            return video_links
            
        except Exception as e:
            print(f"❌ 执行失败: {e}")
            return []
    
    def _extract_video_links(self, text: str) -> List[str]:
        """从文本中提取 TikTok 视频链接"""
        # TikTok 视频链接模式
        patterns = [
            r'https?://(?:www\.)?tiktok\.com/@[\w.]+/video/\d+',
            r'https?://vm\.tiktok\.com/\w+',
            r'https?://vt\.tiktok\.com/\w+',
        ]
        
        links = []
        for pattern in patterns:
            matches = re.findall(pattern, text)
            links.extend(matches)
        
        # 去重
        return list(set(links))
    
    def get_trending_by_hashtag(self, hashtag: str, limit: int = 10) -> List[str]:
        """
        通过话题标签获取热门视频
        """
        # TikTok 话题页面
        url = f"https://www.tiktok.com/tag/{hashtag}"
        return self.extract_from_url(url)[:limit]
    
    def get_user_videos(self, username: str, limit: int = 10) -> List[str]:
        """
        获取指定用户的视频
        """
        url = f"https://www.tiktok.com/@{username}"
        return self.extract_from_url(url)[:limit]
    
    def save_links(self, links: List[str], filename: str = "tiktok_links.txt"):
        """保存链接到文件"""
        filepath = os.path.join(self.output_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            for link in links:
                f.write(link + '\n')
        print(f"📁 链接已保存: {filepath}")
        return filepath

def download_from_file(links_file: str, output_dir: str = "./tiktok_downloads"):
    """
    从链接文件批量下载视频
    """
    if not os.path.exists(links_file):
        print(f"❌ 文件不存在: {links_file}")
        return
    
    with open(links_file, 'r', encoding='utf-8') as f:
        links = [line.strip() for line in f if line.strip()]
    
    print(f"📋 找到 {len(links)} 个视频链接")
    
    success_count = 0
    for i, link in enumerate(links, 1):
        print(f"\n[{i}/{len(links)}] 处理: {link}")
        
        # 调用 tiktok_downloader.py
        result = subprocess.run([
            sys.executable,
            os.path.join(os.path.dirname(__file__), "tiktok_downloader.py"),
            link
        ], capture_output=True, text=True, timeout=120)
        
        if result.returncode == 0:
            success_count += 1
        else:
            print(f"   ❌ 失败: {result.stderr}")
    
    print(f"\n✅ 下载完成: {success_count}/{len(links)} 个视频")

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='TikTok 视频链接获取工具')
    parser.add_argument('--hashtag', '-t', help='按话题标签搜索 (如: AI, 科技)')
    parser.add_argument('--user', '-u', help='获取指定用户的视频')
    parser.add_argument('--download', '-d', action='store_true', help='获取链接后立即下载')
    parser.add_argument('--from-file', '-f', help='从文件读取链接并下载')
    parser.add_argument('--limit', '-l', type=int, default=10, help='最大视频数量')
    
    args = parser.parse_args()
    
    extractor = TikTokLinkExtractor()
    
    if args.from_file:
        # 从文件下载
        download_from_file(args.from_file)
    elif args.hashtag:
        # 按话题搜索
        print(f"🔍 搜索话题: #{args.hashtag}")
        links = extractor.get_trending_by_hashtag(args.hashtag, args.limit)
        print(f"✅ 找到 {len(links)} 个视频")
        
        if links:
            for i, link in enumerate(links, 1):
                print(f"  {i}. {link}")
            
            # 保存链接
            links_file = extractor.save_links(links, f"hashtag_{args.hashtag}_links.txt")
            
            if args.download:
                download_from_file(links_file)
    elif args.user:
        # 获取用户视频
        print(f"🔍 获取用户: @{args.user}")
        links = extractor.get_user_videos(args.user, args.limit)
        print(f"✅ 找到 {len(links)} 个视频")
        
        if links:
            for i, link in enumerate(links, 1):
                print(f"  {i}. {link}")
            
            links_file = extractor.save_links(links, f"user_{args.user}_links.txt")
            
            if args.download:
                download_from_file(links_file)
    else:
        parser.print_help()
        print("\n💡 示例:")
        print("  # 搜索 AI 话题的热门视频")
        print("  python3 tiktok_link_extractor.py -t AI -d")
        print("\n  # 获取某个用户的视频")
        print("  python3 tiktok_link_extractor.py -u username -d")

if __name__ == "__main__":
    main()
