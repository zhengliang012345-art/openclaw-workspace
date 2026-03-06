#!/usr/bin/env python3
"""
TikTok 热门视频抓取工具
功能：访问TikTok官方热门榜单，抓取视频信息，并下载视频
"""

import json
import os
import subprocess
import sys
from datetime import datetime
from typing import List, Dict

class TikTokScraper:
    def __init__(self, output_dir: str = "./tiktok_downloads"):
        self.output_dir = output_dir
        self.data_file = os.path.join(output_dir, "trending_videos.json")
        os.makedirs(output_dir, exist_ok=True)
    
    def get_trending_videos(self, limit: int = 10) -> List[Dict]:
        """
        使用agent-browser访问TikTok热门榜单页面
        返回视频信息列表
        """
        print(f"🔍 正在抓取TikTok热门榜单...")
        
        # 使用agent-browser访问TikTok
        # 注意：TikTok需要处理登录墙和反爬机制
        cmd = [
            "python3", "-c",
            f"""
import subprocess
import json

# 使用agent-browser访问TikTok
result = subprocess.run([
    "agent-browser", "navigate",
    "--url", "https://www.tiktok.com/foryou",
    "--wait", "5"
], capture_output=True, text=True, timeout=30)

print(result.stdout)
if result.stderr:
    print(result.stderr, file=sys.stderr)
"""
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            print(result.stdout)
            if result.returncode != 0:
                print(f"❌ 访问失败: {result.stderr}")
                return []
        except Exception as e:
            print(f"❌ 执行失败: {e}")
            return []
        
        # 由于TikTok的反爬机制较强，这里提供一个模拟示例
        # 实际使用时需要更复杂的浏览器自动化策略
        print("⚠️ 注意：TikTok有严格的反爬机制，需要特殊处理")
        return []
    
    def download_video(self, video_url: str, video_id: str) -> str:
        """
        使用yt-dlp下载视频
        """
        output_path = os.path.join(self.output_dir, f"{video_id}.mp4")
        
        cmd = [
            "yt-dlp",
            "--no-warnings",
            "--merge-output-format", "mp4",
            "-o", output_path,
            video_url
        ]
        
        try:
            print(f"⬇️  正在下载: {video_url}")
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
            
            if result.returncode == 0:
                print(f"✅ 下载完成: {output_path}")
                return output_path
            else:
                print(f"❌ 下载失败: {result.stderr}")
                return ""
        except Exception as e:
            print(f"❌ 下载异常: {e}")
            return ""
    
    def save_metadata(self, videos: List[Dict]):
        """
        保存视频元数据
        """
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump({
                'scraped_at': datetime.now().isoformat(),
                'videos': videos
            }, f, ensure_ascii=False, indent=2)
        print(f"📁 元数据已保存: {self.data_file}")

def main():
    scraper = TikTokScraper()
    
    print("="*60)
    print("TikTok 热门视频抓取工具")
    print("="*60)
    
    # 抓取热门视频列表
    videos = scraper.get_trending_videos(limit=10)
    
    if not videos:
        print("\n⚠️  由于TikTok的反爬机制，自动抓取需要更复杂的处理方案：")
        print("1. 使用真实的浏览器环境（Playwright/Puppeteer）")
        print("2. 处理登录验证")
        print("3. 模拟真实用户行为")
        print("\n替代方案：")
        print("- 如果你有具体的TikTok视频链接，可以直接下载")
        print("- 使用第三方TikTok API服务")
        return
    
    # 下载视频
    for i, video in enumerate(videos, 1):
        print(f"\n[{i}/{len(videos)}]")
        scraper.download_video(video['url'], video['id'])
    
    # 保存元数据
    scraper.save_metadata(videos)
    
    print(f"\n✅ 任务完成！视频保存在: {scraper.output_dir}")

if __name__ == "__main__":
    main()
