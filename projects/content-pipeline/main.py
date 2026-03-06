#!/usr/bin/env python3
"""
内容创作流水线 v2.1 - 内置 AI 版本
使用 OpenClaw 内置 AI，无需外部 API Key
"""

import sys
import json
import os
from datetime import datetime

os.chdir(os.path.dirname(os.path.abspath(__file__)))

from src.trend_monitor import TrendMonitor
from src.feishu_publisher import FeishuPublisher

def show_trends():
    """显示当前热点"""
    print("🔍 正在抓取热点话题...")
    monitor = TrendMonitor()
    trends = monitor.get_all_trends()
    
    print(f"\n✅ 找到 {len(trends)} 个热点话题\n")
    print("-" * 80)
    
    for i, trend in enumerate(trends[:10], 1):
        score = trend.get('score', 'N/A')
        source = trend['source']
        title = trend['title'][:70]
        print(f"{i:2d}. [{source:15s}] {title:70s} ({score})")
    
    os.makedirs('data', exist_ok=True)
    with open('data/trends.json', 'w', encoding='utf-8') as f:
        json.dump(trends, f, ensure_ascii=False, indent=2)
    
    print("\n💾 热点已保存到 data/trends.json")
    return trends

def prepare_generation(index: int):
    """准备文章生成 - 保存所需数据供 AI 使用"""
    
    if not os.path.exists('data/trends.json'):
        print("⚠️  未找到热点数据，先执行: python main.py trends")
        return None
    
    with open('data/trends.json', 'r', encoding='utf-8') as f:
        trends = json.load(f)
    
    if not trends:
        print("⚠️  没有热点数据")
        return None
    
    if index < 1 or index > len(trends):
        print(f"请选择 1-{len(trends)} 之间的数字")
        return None
    
    trend = trends[index - 1]
    
    print(f"\n📄 正在准备生成数据...")
    print(f"   标题: {trend['title'][:60]}...")
    print(f"   来源: {trend['source']}")
    print(f"   URL: {trend['url']}")
    
    # 获取原文内容
    print("\n📥 正在获取原文内容...")
    try:
        import requests
        proxy = {'http': 'socks5://127.0.0.1:40000', 'https': 'socks5://127.0.0.1:40000'}
        response = requests.get(trend['url'], proxies=proxy, timeout=20)
        
        # 简单提取文本
        from html.parser import HTMLParser
        class TextExtractor(HTMLParser):
            def __init__(self):
                super().__init__()
                self.text = []
                self.in_script = False
            
            def handle_starttag(self, tag, attrs):
                if tag in ['script', 'style']:
                    self.in_script = True
            
            def handle_endtag(self, tag):
                if tag in ['script', 'style']:
                    self.in_script = False
            
            def handle_data(self, data):
                if not self.in_script:
                    self.text.append(data.strip())
        
        extractor = TextExtractor()
        extractor.feed(response.text)
        source_text = ' '.join(filter(None, extractor.text))
        source_content = source_text[:5000]  # 取前5000字符
        
    except Exception as e:
        print(f"⚠️  获取原文失败: {e}")
        source_content = trend['title']
    
    # 保存生成任务
    timestamp = datetime.now().strftime('%m%d_%H%M')
    task = {
        'index': index,
        'trend': trend,
        'source_content': source_content,
        'timestamp': timestamp,
        'status': 'pending'
    }
    
    os.makedirs('output', exist_ok=True)
    task_file = f"output/gen_task_{timestamp}.json"
    with open(task_file, 'w', encoding='utf-8') as f:
        json.dump(task, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ 生成任务已准备")
    print(f"   任务文件: {task_file}")
    print(f"\n🤖 现在可以使用内置 AI 生成文章")
    print(f"   运行: python generate_with_ai.py {task_file}")
    
    return task_file

def save_article(article_data: dict, filename: str = None):
    """保存生成的文章"""
    if not filename:
        timestamp = datetime.now().strftime('%m%d_%H%M')
        filename = f"output/article_{timestamp}.json"
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(article_data, f, ensure_ascii=False, indent=2)
    
    print(f"✅ 文章已保存: {filename}")
    
    # 同时保存 Markdown 版本
    md_filename = filename.replace('.json', '.md')
    with open(md_filename, 'w', encoding='utf-8') as f:
        f.write(f"# {article_data.get('title', 'Untitled')}\n\n")
        f.write(f"> {article_data.get('summary', '')}\n\n")
        f.write(article_data.get('content', ''))
    
    print(f"✅ Markdown 版本: {md_filename}")
    return filename

def publish_to_feishu(article_file: str = None):
    """发布到飞书"""
    if not article_file:
        import glob
        article_files = glob.glob('output/article_*.json')
        if not article_files:
            print("❌ 未找到文章文件")
            return None
        article_file = max(article_files, key=os.path.getctime)
    
    print(f"\n📤 准备飞书文档...")
    
    with open(article_file, 'r', encoding='utf-8') as f:
        article = json.load(f)
    
    publisher = FeishuPublisher()
    local_file = publisher.save_as_local_doc(article)
    
    print(f"\n✅ 飞书文档格式已准备: {local_file}")
    print(f"\n💡 提示：可以将此文件内容复制到飞书文档")
    
    return local_file

def show_help():
    print("""
🚀 内容创作流水线 v2.1 - 内置 AI 版本（无需 API Key）

Usage: python main.py <command> [options]

Commands:
  trends              获取当前热点话题
  prepare <index>    准备生成数据（index: 热点编号 1-10）
  publish [file]      发布到飞书格式
  
AI 生成流程:
  1. python main.py trends              → 获取热点
  2. python main.py prepare 1           → 准备数据
  3. 使用内置 AI 生成文章（我会自动完成）
  4. python main.py publish             → 推送到飞书格式

或直接告诉我：
  "帮我生成第1个热点的文章"  → 我直接帮你完成全部步骤

特点:
  ✅ 无需配置 API Key
  ✅ 使用 OpenClaw 内置 AI
  ✅ 直接生成完整文章
""")

def main():
    if len(sys.argv) < 2:
        show_help()
        return
    
    command = sys.argv[1]
    
    if command == "trends":
        show_trends()
    
    elif command == "prepare":
        if len(sys.argv) < 3:
            print("⚠️  请指定热点编号")
            return
        try:
            index = int(sys.argv[2])
            prepare_generation(index)
        except ValueError:
            print("⚠️  编号必须是数字")
    
    elif command == "publish":
        article_file = sys.argv[2] if len(sys.argv) > 2 else None
        publish_to_feishu(article_file)
    
    else:
        show_help()

if __name__ == "__main__":
    main()
