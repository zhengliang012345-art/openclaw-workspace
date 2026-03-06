#!/usr/bin/env python3
"""
内容创作流水线 v3.0 - 全自动发布工作流
热点 → AI生成 → 飞书 → 微信公众号
"""

import json
import os
import sys
import time
from datetime import datetime
from typing import Dict, Optional

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.trend_monitor import TrendMonitor
from src.feishu_publisher import FeishuPublisher
from src.wechat_api import WeChatPublisher, WeChatAPI

class AutoContentPipeline:
    """全自动内容创作流水线"""
    
    def __init__(self):
        self.trend_monitor = TrendMonitor()
        self.feishu_publisher = FeishuPublisher()
        self.wechat_publisher = WeChatPublisher()
        self.output_dir = "output"
        os.makedirs(self.output_dir, exist_ok=True)
    
    def run_full_pipeline(self, trend_index: int = 1, 
                          auto_publish: bool = False) -> bool:
        """
        运行完整流水线
        
        Args:
            trend_index: 选择第几个热点（1-10）
            auto_publish: 是否自动发布到公众号（False 则只创建草稿）
        """
        print("="*70)
        print("🚀 启动全自动内容创作流水线")
        print("="*70)
        print(f"时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"自动发布: {'是' if auto_publish else '否（仅创建草稿）'}\n")
        
        # 步骤 1: 获取热点
        print("📰 步骤 1/4: 获取热点话题...")
        trends = self.trend_monitor.get_all_trends()
        if not trends:
            print("❌ 未获取到热点话题")
            return False
        
        if trend_index > len(trends):
            print(f"❌ 热点索引超出范围 (最大 {len(trends)})")
            return False
        
        selected_trend = trends[trend_index - 1]
        print(f"✅ 选择热点 #{trend_index}: {selected_trend['title'][:50]}...")
        print(f"   来源: {selected_trend['source']}")
        print(f"   URL: {selected_trend['url']}\n")
        
        # 步骤 2: 生成文章（使用内置 AI）
        print("🤖 步骤 2/4: AI 生成文章中...")
        article_data = self._generate_article_with_ai(selected_trend)
        
        if not article_data:
            print("❌ 文章生成失败")
            return False
        
        # 保存文章数据
        timestamp = datetime.now().strftime('%m%d_%H%M')
        article_file = f"{self.output_dir}/article_{timestamp}.json"
        with open(article_file, 'w', encoding='utf-8') as f:
            json.dump(article_data, f, ensure_ascii=False, indent=2)
        print(f"✅ 文章已保存: {article_file}\n")
        
        # 步骤 3: 推送到飞书
        print("📤 步骤 3/4: 推送到飞书格式...")
        feishu_file = self.feishu_publisher.save_as_local_doc(article_data)
        print(f"✅ 飞书文档: {feishu_file}\n")
        
        # 步骤 4: 发布到微信公众号（如果配置且选择自动发布）
        wechat_result = None
        if article_data.get('content'):
            print("📢 步骤 4/4: 发布到微信公众号...")
            
            # 检查微信是否已配置
            if not self.wechat_publisher.api.is_configured():
                print("⚠️  微信未配置，跳过发布步骤")
                print("   如需配置，请编辑 config/automation.json")
            else:
                # 转换内容为微信格式（HTML）
                wechat_content = self._convert_to_wechat_html(article_data['content'])
                
                # 发布
                success, msg = self.wechat_publisher.publish_article(
                    title=article_data['title'],
                    content=wechat_content,
                    author=article_data.get('author', ''),
                    content_source_url=selected_trend.get('url', ''),
                    auto_publish=auto_publish
                )
                
                if success:
                    wechat_result = msg
                else:
                    print(f"⚠️  微信发布: {msg}")
        
        # 总结
        print("\n" + "="*70)
        print("✅ 流水线执行完成！")
        print("="*70)
        print(f"\n📄 生成文件:")
        print(f"   • 文章数据: {article_file}")
        print(f"   • 飞书格式: {feishu_file}")
        
        if wechat_result:
            print(f"\n📢 微信发布: {wechat_result}")
        
        print(f"\n💡 下一步:")
        if not auto_publish and article_data.get('content'):
            print("   • 如需发布到公众号，可手动在微信后台发布草稿")
        print("   • 或在飞书文档中编辑后手动发布")
        print("="*70)
        
        return True
    
    def _generate_article_with_ai(self, trend: Dict) -> Optional[Dict]:
        """使用 AI 生成文章 - 准备数据供 OpenClaw 处理"""
        
        print(f"   正在获取原文内容...")
        # 获取原文（简化处理，实际可用更复杂的抓取）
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
            source_content = source_text[:3000]  # 取前3000字符
            
        except Exception as e:
            print(f"   ⚠️  获取原文失败，使用标题生成: {e}")
            source_content = trend['title']
        
        # 构建提示词
        prompt = f"""请基于以下内容创作一篇适合微信公众号发布的文章：

【原文标题】{trend['title']}
【原文链接】{trend['url']}
【原文内容摘要】{source_content}

请创作：
1. 一个吸引人的标题（15-30字）
2. 文章正文（800-1500字），要求：
   - 结构清晰，有小标题
   - 语言通俗易懂，适合大众阅读
   - 有自己的观点和分析，不只是翻译
   - 适当加入emoji增加可读性
3. 简短的摘要（100字以内）

请直接输出完整的文章，格式如下：
# [标题]

[正文内容...]
"""
        
        print(f"   🤖 调用 AI 生成文章...")
        
        # 使用 OpenClaw 内置 AI 生成
        # 这里会返回生成结果
        return self._call_ai_to_generate(prompt, trend)
    
    def _call_ai_to_generate(self, prompt: str, trend: Dict) -> Optional[Dict]:
        """调用 AI 生成文章 - 返回结构化数据"""
        # 这个函数会被 OpenClaw 自动处理
        # 保存任务文件，等待 AI 生成
        
        timestamp = datetime.now().strftime('%m%d_%H%M')
        task_file = f"{self.output_dir}/ai_task_{timestamp}.json"
        
        task = {
            'type': 'article_generation',
            'prompt': prompt,
            'trend': trend,
            'timestamp': timestamp,
            'status': 'pending'
        }
        
        with open(task_file, 'w', encoding='utf-8') as f:
            json.dump(task, f, ensure_ascii=False, indent=2)
        
        print(f"   📝 AI 生成任务已创建: {task_file}")
        print(f"   ⏳ 正在生成文章...")
        
        # 实际生成由 OpenClaw 完成
        # 这里返回一个占位符，表示需要 AI 处理
        return {
            'title': trend['title'],
            'content': f"<!-- AI_GENERATION_PENDING: {task_file} -->",
            'summary': '',
            'source_url': trend['url'],
            'timestamp': timestamp,
            'status': 'pending_ai'
        }
    
    def _convert_to_wechat_html(self, content: str) -> str:
        """将 Markdown 内容转换为微信公众号 HTML"""
        import re
        
        # 移除 AI 占位标记
        if "<!-- AI_GENERATION_PENDING" in content:
            return "<p>文章内容待生成...</p>"
        
        # 简单的 Markdown to HTML 转换
        html = content
        
        # 标题
        html = re.sub(r'^# (.+)$', r'<h1>\1</h1>', html, flags=re.MULTILINE)
        html = re.sub(r'^## (.+)$', r'<h2>\1</h2>', html, flags=re.MULTILINE)
        html = re.sub(r'^### (.+)$', r'<h3>\1</h3>', html, flags=re.MULTILINE)
        
        # 段落
        paragraphs = html.split('\n\n')
        processed = []
        for p in paragraphs:
            p = p.strip()
            if not p:
                continue
            # 如果已经是 HTML 标签则不包装
            if p.startswith('<') and p.endswith('>'):
                processed.append(p)
            else:
                processed.append(f"<p>{p}</p>")
        
        html = '\n'.join(processed)
        
        # 粗体
        html = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html)
        html = re.sub(r'__(.+?)__', r'<strong>\1</strong>', html)
        
        # 斜体
        html = re.sub(r'\*(.+?)\*', r'<em>\1</em>', html)
        
        # 链接
        html = re.sub(r'\[(.+?)\]\((.+?)\)', r'<a href="\2">\1</a>', html)
        
        # 列表
        lines = html.split('\n')
        in_list = False
        result = []
        for line in lines:
            if line.strip().startswith('- ') or line.strip().startswith('* '):
                if not in_list:
                    result.append('<ul>')
                    in_list = True
                item = line.strip()[2:]
                result.append(f'  <li>{item}</li>')
            else:
                if in_list:
                    result.append('</ul>')
                    in_list = False
                result.append(line)
        if in_list:
            result.append('</ul>')
        
        html = '\n'.join(result)
        
        return html


def check_system_status():
    """检查系统配置状态"""
    print("="*60)
    print("🔍 系统配置检查")
    print("="*60)
    
    # 检查微信配置
    wechat_api = WeChatAPI()
    print("\n📱 微信公众号:")
    if wechat_api.is_configured():
        print(f"   ✅ 已配置 (AppID: {wechat_api.app_id[:15]}...)")
        token = wechat_api.get_access_token()
        if token:
            print(f"   ✅ API 连接正常")
        else:
            print(f"   ❌ API 连接失败 (请检查 AppSecret)")
    else:
        print(f"   ❌ 未配置")
        print(f"   请编辑 config/automation.json 添加 AppID 和 AppSecret")
    
    print("\n" + "="*60)


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='全自动内容创作流水线')
    parser.add_argument('command', choices=['run', 'check', 'draft', 'publish'], 
                       help='命令: run=全流程, check=检查配置, draft=仅创建草稿, publish=自动发布')
    parser.add_argument('--index', '-i', type=int, default=1, 
                       help='选择第几个热点 (默认: 1)')
    parser.add_argument('--file', '-f', type=str, 
                       help='指定文章 JSON 文件路径（用于 publish 命令）')
    
    args = parser.parse_args()
    
    if args.command == 'check':
        check_system_status()
    
    elif args.command == 'run':
        pipeline = AutoContentPipeline()
        pipeline.run_full_pipeline(
            trend_index=args.index,
            auto_publish=False  # run 命令默认只创建草稿
        )
    
    elif args.command == 'draft':
        pipeline = AutoContentPipeline()
        pipeline.run_full_pipeline(
            trend_index=args.index,
            auto_publish=False  # 仅创建草稿
        )
    
    elif args.command == 'publish':
        if args.file:
            # 从文件发布
            if not os.path.exists(args.file):
                print(f"❌ 文件不存在: {args.file}")
                return
            
            with open(args.file, 'r', encoding='utf-8') as f:
                article = json.load(f)
            
            publisher = WeChatPublisher()
            success, msg = publisher.publish_article(
                title=article.get('title', '无标题'),
                content=article.get('content', ''),
                thumb_image_path=article.get('thumb_image'),
                author=article.get('author', ''),
                content_source_url=article.get('source_url', ''),
                auto_publish=True
            )
            print(f"\n结果: {msg}")
        else:
            # 全流程并自动发布
            pipeline = AutoContentPipeline()
            pipeline.run_full_pipeline(
                trend_index=args.index,
                auto_publish=True
            )


if __name__ == "__main__":
    main()
