#!/usr/bin/env python3
"""
TikTok 视频下载工具 - 简化版
功能：通过视频链接下载TikTok视频（无需登录）
"""

import os
import subprocess
import sys
from urllib.parse import urlparse

def download_tiktok_video(video_url: str, output_dir: str = "./tiktok_downloads"):
    """
    下载单个TikTok视频
    
    Args:
        video_url: TikTok视频链接 (如 https://www.tiktok.com/@username/video/1234567890)
        output_dir: 下载目录
    """
    os.makedirs(output_dir, exist_ok=True)
    
    # 验证URL
    parsed = urlparse(video_url)
    if 'tiktok.com' not in parsed.netloc:
        print(f"❌ 无效的TikTok链接: {video_url}")
        return False
    
    # 提取视频ID
    path_parts = parsed.path.split('/')
    video_id = path_parts[-1] if path_parts[-1] else path_parts[-2]
    
    output_path = os.path.join(output_dir, f"tiktok_{video_id}.mp4")
    
    # 使用yt-dlp下载
    cmd = [
        "yt-dlp",
        "--no-warnings",
        "--format", "best",
        "--merge-output-format", "mp4",
        "-o", output_path,
        video_url
    ]
    
    print(f"⬇️  正在下载视频...")
    print(f"   URL: {video_url}")
    print(f"   输出: {output_path}")
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        
        if result.returncode == 0:
            print(f"✅ 下载成功: {output_path}")
            return True
        else:
            print(f"❌ 下载失败")
            print(f"错误信息: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ 执行异常: {e}")
        return False

def main():
    if len(sys.argv) < 2:
        print("用法: python3 tiktok_downloader.py <TikTok视频链接>")
        print("示例: python3 tiktok_downloader.py https://www.tiktok.com/@user/video/1234567890")
        sys.exit(1)
    
    video_url = sys.argv[1]
    download_tiktok_video(video_url)

if __name__ == "__main__":
    main()
