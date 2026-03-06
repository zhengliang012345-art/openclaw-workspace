#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
海外AI文章翻译工作流脚本
功能：自动抓取、翻译和改写海外AI文章为中文公众号文章
"""

import os
import sys
import re
import json
import argparse
import hashlib
from datetime import datetime
from urllib.parse import urlparse
from pathlib import Path

# 尝试导入可选依赖
try:
    import requests
    from urllib3.util.retry import Retry
    from requests.adapters import HTTPAdapter
    HAS_REQUESTS = True
except ImportError:
    HAS_REQUESTS = False

try:
    from bs4 import BeautifulSoup
    HAS_BS4 = True
except ImportError:
    HAS_BS4 = False

try:
    import trafilatura
    HAS_TRAFILATURA = True
except ImportError:
    HAS_TRAFILATURA = False

# 配置文件
DEFAULT_CONFIG = {
    "proxy": {
        "http": "socks5://127.0.0.1:40000",
        "https": "socks5://127.0.0.1:40000"
    },
    "output_dir": "translated",
    "openai_api_key": os.getenv("OPENAI_API_KEY", ""),
    "openai_base_url": os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"),
    "model": os.getenv("TRANSLATION_MODEL", "gpt-4o-mini"),
    "temperature": 0.7,
    "max_tokens": 4000,
    "timeout": 60,
    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}


class ArticleTranslator:
    """文章翻译器主类"""
    
    def __init__(self, config=None):
        self.config = {**DEFAULT_CONFIG, **(config or {})}
        self.session = self._create_session()
        
    def _create_session(self):
        """创建带有重试机制和代理的会话"""
        if not HAS_REQUESTS:
            return None
            
        session = requests.Session()
        
        # 设置重试策略
        retry_strategy = Retry(
            total=3,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        
        # 设置代理
        if self.config.get("proxy"):
            session.proxies.update(self.config["proxy"])
        
        # 设置请求头
        session.headers.update({
            "User-Agent": self.config["user_agent"],
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Accept-Encoding": "gzip, deflate, br",
            "DNT": "1",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1",
        })
        
        return session
    
    def fetch_article(self, url):
        """
        抓取文章内容
        优先使用 trafilatura，回退到 BeautifulSoup
        """
        print(f"[1/5] 正在抓取文章: {url}")
        
        if not HAS_REQUESTS:
            raise ImportError("需要安装 requests 库: pip install requests[socks]")
        
        try:
            response = self.session.get(url, timeout=self.config["timeout"])
            response.raise_for_status()
            html_content = response.text
        except Exception as e:
            raise Exception(f"抓取文章失败: {e}")
        
        # 提取内容
        result = self._extract_content(html_content, url)
        
        if not result or not result.get("title") or not result.get("content"):
            raise Exception("无法提取文章正文内容")
        
        print(f"  ✓ 提取成功: {result['title'][:50]}...")
        print(f"  ✓ 内容长度: {len(result['content'])} 字符")
        
        return result
    
    def _extract_content(self, html, url):
        """从HTML中提取文章内容"""
        result = {"url": url, "title": "", "content": "", "author": "", "date": ""}
        
        # 方案1: 使用 trafilatura (效果最好)
        if HAS_TRAFILATURA:
            try:
                extracted = trafilatura.extract(
                    html,
                    url=url,
                    output_format="json",
                    include_comments=False,
                    include_tables=True,
                    include_images=False,
                    deduplicate=True,
                )
                if extracted:
                    data = json.loads(extracted)
                    result["title"] = data.get("title", "")
                    result["content"] = data.get("text", "")
                    result["author"] = data.get("author", "")
                    result["date"] = data.get("date", "")
                    return result
            except Exception as e:
                print(f"  ! trafilatura 提取失败，尝试备用方案: {e}")
        
        # 方案2: 使用 BeautifulSoup
        if HAS_BS4:
            try:
                soup = BeautifulSoup(html, 'lxml')
                
                # 提取标题
                title_tag = soup.find('h1') or soup.find('title')
                if title_tag:
                    result["title"] = title_tag.get_text(strip=True)
                
                # 尝试多种选择器提取正文
                content_selectors = [
                    'article',
                    '[class*="article"]',
                    '[class*="post"]',
                    '[class*="content"]',
                    'main',
                    '.entry-content',
                    '.post-content',
                    '#content',
                    '.blog-post',
                ]
                
                content = ""
                for selector in content_selectors:
                    element = soup.select_one(selector)
                    if element:
                        # 清理脚本和样式
                        for script in element.find_all(["script", "style", "nav", "header", "footer"]):
                            script.decompose()
                        content = element.get_text(separator='\n', strip=True)
                        if len(content) > 500:  # 足够长的内容才认为是正文
                            break
                
                # 如果没有找到，提取所有段落
                if not content:
                    paragraphs = soup.find_all('p')
                    content = '\n\n'.join(p.get_text(strip=True) for p in paragraphs if len(p.get_text(strip=True)) > 50)
                
                result["content"] = content
                return result
                
            except Exception as e:
                print(f"  ! BeautifulSoup 提取失败: {e}")
        
        return result
    
    def translate_content(self, article):
        """
        使用AI翻译文章内容
        """
        print("[2/5] 正在翻译标题...")
        chinese_title = self._call_ai(
            system_prompt="你是一个专业的翻译专家。请将以下英文标题翻译成简洁、吸引人的中文标题。只返回翻译后的标题，不要添加任何解释。",
            user_content=article["title"]
        )
        
        print("[3/5] 正在翻译正文...")
        # 分段翻译，避免超出token限制
        content = article["content"]
        max_chunk_size = 3000
        
        if len(content) <= max_chunk_size:
            chinese_content = self._call_ai(
                system_prompt="""你是一个专业的中英翻译专家。请将以下英文文章翻译成流畅、自然的中文。
要求：
1. 保持原文的语气和风格
2. 专业术语保留英文或提供中文注释
3. 使用markdown格式输出
4. 确保段落结构清晰""",
                user_content=content
            )
        else:
            # 分段翻译
            chunks = self._split_content(content, max_chunk_size)
            translated_chunks = []
            for i, chunk in enumerate(chunks, 1):
                print(f"  翻译第 {i}/{len(chunks)} 段...")
                translated = self._call_ai(
                    system_prompt="""你是一个专业的中英翻译专家。请将以下英文段落翻译成流畅、自然的中文。
要求：
1. 保持原文的语气和风格
2. 专业术语保留英文或提供中文注释
3. 确保翻译连贯，适合公众号发布""",
                    user_content=chunk
                )
                translated_chunks.append(translated)
            chinese_content = "\n\n".join(translated_chunks)
        
        print(f"  ✓ 翻译完成")
        
        return {
            "original_title": article["title"],
            "chinese_title": chinese_title.strip(),
            "original_content": article["content"],
            "chinese_content": chinese_content,
            "url": article["url"],
            "author": article.get("author", ""),
            "date": article.get("date", "")
        }
    
    def rewrite_for_wechat(self, translated):
        """
        改写为公众号风格
        """
        print("[4/5] 正在改写为公众号风格...")
        
        rewrite_prompt = """你是一个资深的新媒体编辑，擅长将技术文章改写成适合微信公众号发布的爆款文章。

改写要求：
1. 开头添加引人入胜的开场白（1-2段），用hook吸引读者
2. 使用小标题（##）将文章分成3-5个部分，结构清晰
3. 每部分添加 emoji 增加可读性
4. 语言风格亲切、易懂，避免过于学术化
5. 结尾添加总结和行动号召
6. 在适当位置添加 "💡 划重点" 或 "⚠️ 注意" 等提示框
7. 保留原文的核心观点和技术细节
8. 全文控制在 2000-3000 字左右

请基于以下翻译内容，改写成一篇适合公众号发布的文章："""
        
        rewritten = self._call_ai(
            system_prompt=rewrite_prompt,
            user_content=translated["chinese_content"]
        )
        
        print("  ✓ 改写完成")
        
        return {
            **translated,
            "wechat_content": rewritten
        }
    
    def _call_ai(self, system_prompt, user_content):
        """调用AI API"""
        if not HAS_REQUESTS:
            raise ImportError("需要安装 requests 库")
        
        api_key = self.config.get("openai_api_key")
        if not api_key:
            raise ValueError("未设置 OpenAI API Key，请设置 OPENAI_API_KEY 环境变量")
        
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": self.config["model"],
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            "temperature": self.config["temperature"],
            "max_tokens": self.config["max_tokens"]
        }
        
        try:
            response = requests.post(
                f"{self.config['openai_base_url']}/chat/completions",
                headers=headers,
                json=data,
                proxies=self.config.get("proxy"),
                timeout=120
            )
            response.raise_for_status()
            result = response.json()
            return result["choices"][0]["message"]["content"]
        except Exception as e:
            raise Exception(f"AI API 调用失败: {e}")
    
    def _split_content(self, content, max_size):
        """将长内容分割成较小的块"""
        paragraphs = content.split('\n\n')
        chunks = []
        current_chunk = ""
        
        for para in paragraphs:
            if len(current_chunk) + len(para) < max_size:
                current_chunk += para + "\n\n"
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = para + "\n\n"
        
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks
    
    def save_article(self, article, output_dir=None):
        """
        保存文章到Markdown文件
        """
        print("[5/5] 正在保存文章...")
        
        output_dir = output_dir or self.config["output_dir"]
        os.makedirs(output_dir, exist_ok=True)
        
        # 生成文件名
        url_hash = hashlib.md5(article["url"].encode()).hexdigest()[:8]
        date_str = datetime.now().strftime("%Y%m%d")
        safe_title = re.sub(r'[^\w\u4e00-\u9fff-]', '_', article["chinese_title"][:30])
        filename = f"{date_str}_{safe_title}_{url_hash}.md"
        filepath = os.path.join(output_dir, filename)
        
        # 生成Markdown内容
        md_content = self._generate_markdown(article)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(md_content)
        
        print(f"  ✓ 文章已保存: {filepath}")
        
        return filepath
    
    def _generate_markdown(self, article):
        """生成Markdown格式的文章内容"""
        now = datetime.now().strftime("%Y-%m-%d %H:%M")
        
        content = f"""---
title: "{article['chinese_title']}"
date: {now}
source: "{article['url']}"
original_title: "{article['original_title']}"
---

# {article['chinese_title']}

> 📎 **原文链接**: [{article['original_title']}]({article['url']})
> 
> 📝 **原作者**: {article.get('author', 'Unknown')}
> 
> ⏰ **翻译时间**: {now}

---

{article['wechat_content']}

---

## 📚 原文参考

**英文标题**: {article['original_title']}

**原文链接**: {article['url']}

---

*本文由 AI 自动翻译生成，如有错误欢迎指正。*
"""
        return content
    
    def process(self, url, output_dir=None):
        """
        完整的工作流程
        """
        print(f"\n{'='*60}")
        print("🚀 开始翻译工作流")
        print(f"{'='*60}\n")
        
        try:
            # 1. 抓取文章
            article = self.fetch_article(url)
            
            # 2. 翻译内容
            translated = self.translate_content(article)
            
            # 3. 改写为公众号风格
            final_article = self.rewrite_for_wechat(translated)
            
            # 4. 保存文章
            filepath = self.save_article(final_article, output_dir)
            
            print(f"\n{'='*60}")
            print("✅ 翻译工作流完成!")
            print(f"{'='*60}")
            print(f"\n📄 输出文件: {filepath}")
            print(f"📌 中文标题: {final_article['chinese_title']}")
            
            return filepath
            
        except Exception as e:
            print(f"\n❌ 错误: {e}")
            sys.exit(1)


def check_dependencies():
    """检查依赖是否安装"""
    missing = []
    
    if not HAS_REQUESTS:
        missing.append("requests[socks]")
    
    if not HAS_TRAFILATURA and not HAS_BS4:
        missing.append("trafilatura 或 beautifulsoup4")
    
    if missing:
        print("⚠️  缺少依赖，请先安装:")
        print(f"   pip install {' '.join(missing)}")
        return False
    
    return True


def main():
    parser = argparse.ArgumentParser(
        description="海外AI文章翻译工作流 - 自动抓取、翻译和改写海外文章",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  # 基本用法
  python scripts/translate_article.py https://example.com/article

  # 指定输出目录
  python scripts/translate_article.py https://example.com/article -o ./my_articles

  # 指定API配置
  export OPENAI_API_KEY="your-api-key"
  export OPENAI_BASE_URL="https://api.openai.com/v1"
  python scripts/translate_article.py https://example.com/article

环境变量:
  OPENAI_API_KEY    - OpenAI API 密钥 (必需)
  OPENAI_BASE_URL   - API 基础URL (可选)
  TRANSLATION_MODEL - 使用的模型，默认 gpt-4o-mini
        """
    )
    
    parser.add_argument("url", help="要翻译的文章URL")
    parser.add_argument("-o", "--output", default="translated", 
                       help="输出目录 (默认: translated)")
    parser.add_argument("--proxy", default=None,
                       help="SOCKS5代理地址 (默认: socks5://127.0.0.1:40000)")
    parser.add_argument("--model", default=None,
                       help="AI模型名称")
    
    args = parser.parse_args()
    
    # 检查依赖
    if not check_dependencies():
        sys.exit(1)
    
    # 检查API Key
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  警告: 未设置 OPENAI_API_KEY 环境变量")
        print("   请设置: export OPENAI_API_KEY='your-api-key'")
        sys.exit(1)
    
    # 创建配置
    config = {}
    if args.proxy:
        config["proxy"] = {
            "http": args.proxy,
            "https": args.proxy
        }
    if args.model:
        config["model"] = args.model
    
    # 运行翻译
    translator = ArticleTranslator(config)
    translator.process(args.url, args.output)


if __name__ == "__main__":
    main()
