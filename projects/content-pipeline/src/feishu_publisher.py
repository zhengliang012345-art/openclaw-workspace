#!/usr/bin/env python3
"""
内容创作流水线 - 飞书文档对接模块
将生成的文章写入飞书文档
"""

import json
import os
from datetime import datetime
from typing import Dict, Optional

class FeishuPublisher:
    def __init__(self, config_path: str = "config/llm.json"):
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        self.enabled = config.get('feishu', {}).get('enabled', True)
        self.folder_token = config.get('feishu', {}).get('folder_token', '')
    
    def format_for_feishu(self, article: Dict) -> str:
        """将文章格式化为飞书文档 Markdown"""
        title = article.get('title', '未命名文章')
        content = article.get('content', '')
        summary = article.get('summary', '')
        tags = article.get('tags', [])
        
        # 构建飞书文档格式
        feishu_doc = f"""# {title}

## 文章信息

- **生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M')}
- **标签**: {', '.join(tags) if tags else '暂无'}
- **摘要**: {summary}

---

## 正文

{content}

---

## 发布状态

- [ ] 内容审核
- [ ] 配图准备
- [ ] 公众号发布
- [ ] 其他平台同步

---

*本文由 AI 辅助生成，仅供参考*
"""
        return feishu_doc
    
    def publish_to_feishu(self, article: Dict, doc_title: Optional[str] = None) -> Optional[str]:
        """
        发布文章到飞书文档
        返回文档链接
        """
        if not self.enabled:
            print("⚠️  飞书文档功能已禁用")
            return None
        
        try:
            # 尝试导入 OpenClaw 的 feishu 工具
            # 注意：这里是在 OpenClaw 环境中运行，可以直接调用 feishu_doc_create
            
            title = doc_title or article.get('title', f"文章草稿_{datetime.now().strftime('%m%d_%H%M')}")
            content = self.format_for_feishu(article)
            
            # 创建飞书文档
            # 使用 OpenClaw 提供的工具函数
            # 这里生成命令供外部调用
            
            doc_info = {
                'title': title,
                'content': content,
                'folder_token': self.folder_token
            }
            
            # 保存到文件，供后续处理
            output_file = f"output/feishu_doc_{datetime.now().strftime('%m%d_%H%M')}.json"
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(doc_info, f, ensure_ascii=False, indent=2)
            
            print(f"✅ 飞书文档数据已准备: {output_file}")
            print(f"   标题: {title}")
            print(f"   字数: {len(content)}")
            
            return output_file
            
        except Exception as e:
            print(f"❌ 飞书文档准备失败: {e}")
            return None
    
    def save_as_local_doc(self, article: Dict, filename: Optional[str] = None) -> str:
        """保存为本地 Markdown 文件（备用方案）"""
        if not filename:
            timestamp = datetime.now().strftime('%m%d_%H%M')
            safe_title = "".join(c for c in article.get('title', 'draft')[:30] if c.isalnum() or c in ' _-')
            filename = f"output/article_{timestamp}_{safe_title}.md"
        
        content = self.format_for_feishu(article)
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"✅ 文章已保存: {filename}")
        return filename

if __name__ == "__main__":
    # 测试
    publisher = FeishuPublisher()
    
    test_article = {
        'title': '测试文章标题',
        'content': '# 这是测试内容\n\n正文在这里...',
        'summary': '这是一个测试摘要',
        'tags': ['AI', '测试'],
        'key_points': ['要点1', '要点2']
    }
    
    # 测试本地保存
    local_file = publisher.save_as_local_doc(test_article)
    print(f"\n本地文件: {local_file}")
