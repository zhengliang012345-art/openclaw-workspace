#!/usr/bin/env python3
"""
抖音（Douyin）视频下载工具
功能：下载抖音热门视频和指定用户视频
"""

import os
import subprocess
import sys
import json
from urllib.parse import urlparse, unquote
from typing import List, Optional

class DouyinDownloader:
    """抖音视频下载器"""
    
    def __init__(self, output_dir: str = "./douyin_downloads"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def download_video(self, video_url: str, filename: Optional[str] = None) -> bool:
        """
        下载单个抖音视频
        
        Args:
            video_url: 抖音视频链接
                - 支持格式1: https://www.douyin.com/video/123456789
                - 支持格式2: https://v.douyin.com/xxxxx (短链接)
            filename: 自定义文件名（可选）
        """
        # 验证URL
        parsed = urlparse(video_url)
        if 'douyin.com' not in parsed.netloc:
            print(f"❌ 无效的抖音链接: {video_url}")
            return False
        
        # 生成输出路径
        if filename:
            output_path = os.path.join(self.output_dir, f"{filename}.mp4")
        else:
            # 从URL提取视频ID
            if '/video/' in video_url:
                video_id = video_url.split('/video/')[-1].split('?')[0][:20]
            else:
                video_id = "douyin_video"
            output_path = os.path.join(self.output_dir, f"douyin_{video_id}.mp4")
        
        # 使用 yt-dlp 下载
        cmd = [
            "yt-dlp",
            "--no-warnings",
            "--format", "best",
            "--merge-output-format", "mp4",
            "-o", output_path,
            video_url
        ]
        
        print(f"⬇️  正在下载抖音视频...")
        print(f"   URL: {video_url[:80]}...")
        print(f"   输出: {output_path}")
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
            
            if result.returncode == 0:
                print(f"✅ 下载成功: {output_path}")
                return True
            else:
                print(f"❌ 下载失败")
                if "429" in result.stderr or "Too Many Requests" in result.stderr:
                    print("⚠️  请求过于频繁，请稍后再试")
                elif "Private" in result.stderr or "private" in result.stderr:
                    print("⚠️  该视频为私密视频，无法下载")
                else:
                    print(f"错误: {result.stderr[:200]}")
                return False
        except Exception as e:
            print(f"❌ 执行异常: {e}")
            return False
    
    def download_user_videos(self, user_url: str, limit: int = 10) -> int:
        """
        下载指定用户的视频列表
        
        Args:
            user_url: 用户主页链接 (如: https://www.douyin.com/user/xxxxx)
            limit: 最多下载数量
        """
        print(f"🔍 正在获取用户视频列表: {user_url}")
        
        output_template = os.path.join(self.output_dir, "%(title)s_%(id)s.%(ext)s")
        
        cmd = [
            "yt-dlp",
            "--no-warnings",
            "--playlist-end", str(limit),
            "--format", "best",
            "--merge-output-format", "mp4",
            "-o", output_template,
            user_url
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            
            if result.returncode == 0:
                print(f"✅ 用户视频下载完成")
                return True
            else:
                print(f"❌ 获取失败: {result.stderr[:200]}")
                return False
        except Exception as e:
            print(f"❌ 执行异常: {e}")
            return False
    
    def download_trending(self, keyword: str = "", limit: int = 10) -> int:
        """
        按关键词搜索并下载热门视频
        
        Args:
            keyword: 搜索关键词 (如: AI, 科技, 美食)
            limit: 最多下载数量
        """
        if not keyword:
            print("❌ 请提供搜索关键词")
            return 0
        
        # 抖音搜索URL格式
        search_url = f"ytsearch{limit}:{keyword} site:douyin.com"
        
        print(f"🔍 搜索关键词: {keyword}")
        
        output_template = os.path.join(self.output_dir, f"{keyword}_%(title)s_%(id)s.%(ext)s")
        
        cmd = [
            "yt-dlp",
            "--no-warnings",
            "--format", "best",
            "--merge-output-format", "mp4",
            "-o", output_template,
            search_url
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            
            if result.returncode == 0:
                print(f"✅ 搜索下载完成")
                return True
            else:
                print(f"❌ 搜索失败: {result.stderr[:200]}")
                return False
        except Exception as e:
            print(f"❌ 执行异常: {e}")
            return False

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='抖音视频下载工具')
    parser.add_argument('url', nargs='?', help='抖音视频链接')
    parser.add_argument('--user', '-u', help='下载用户主页视频')
    parser.add_argument('--search', '-s', help='按关键词搜索下载')
    parser.add_argument('--limit', '-l', type=int, default=10, help='最大下载数量')
    parser.add_argument('--output', '-o', default='./douyin_downloads', help='输出目录')
    
    args = parser.parse_args()
    
    downloader = DouyinDownloader(args.output)
    
    if args.url:
        # 下载单个视频
        success = downloader.download_video(args.url)
        sys.exit(0 if success else 1)
    elif args.user:
        # 下载用户视频
        success = downloader.download_user_videos(args.user, args.limit)
        sys.exit(0 if success else 1)
    elif args.search:
        # 按关键词搜索
        success = downloader.download_trending(args.search, args.limit)
        sys.exit(0 if success else 1)
    else:
        parser.print_help()
        print("\n💡 示例:")
        print("  # 下载单个视频")
        print("  python3 douyin_downloader.py 'https://www.douyin.com/video/123456'")
        print("\n  # 下载用户视频")
        print("  python3 douyin_downloader.py -u 'https://www.douyin.com/user/xxxxx' -l 5")
        print("\n  # 搜索关键词下载")
        print("  python3 douyin_downloader.py -s AI -l 5")

if __name__ == "__main__":
    main()
