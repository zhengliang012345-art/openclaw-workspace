#!/usr/bin/env python3
"""
内容创作流水线 - 内置 LLM 生成模块
使用 OpenClaw 内置 AI 能力生成文章，无需外部 API Key
"""

import json
import os
import sys
from typing import Dict, List

# 添加 OpenClaw 工具路径
sys.path.insert(0, '/usr/lib/node_modules/openclaw')

class LLMGenerator:
    def __init__(self, config_path: str = "config/llm.json"):
        if os.path.exists(config_path):
            with open(config_path, 'r', encoding='utf-8') as f:
                self.config = json.load(f)
        else:
            self.config = {
                "llm": {"max_tokens": 2000, "temperature": 0.7},
                "content": {"min_length": 800, "max_length": 2000}
            }
    
    def generate_article(self, title: str, source_url: str, source_content: str, trend_info: Dict) -> Dict:
        """生成完整文章 - 通过调用 OpenClaw 内置 AI"""
        
        # 构建 prompt
        prompt = self._build_prompt(title, source_url, source_content)
        
        # 保存 prompt 到文件，供 OpenClaw 读取
        prompt_file = f"output/.generate_prompt_{os.getpid()}.txt"
        with open(prompt_file, 'w', encoding='utf-8') as f:
            f.write(prompt)
        
        print(f"   📝 文章生成请求已准备")
        print(f"   💡 使用内置 AI 生成中...")
        
        # 返回结构化数据，实际内容由调用者（我）填充
        return {
            "title": title,
            "source_url": source_url,
            "source": trend_info.get('source', 'Unknown'),
            "prompt_file": prompt_file,
            "content": None,  # 将由调用者填充
            "summary": None,
            "tags": ["AI", "科技"],
            "key_points": []
        }
    
    def _build_prompt(self, title: str, source_url: str, source_content: str) -> str:
        """构建文章生成 prompt"""
        
        prompt = f"""你是一位专业的科技内容创作者，请基于以下原文撰写一篇完整的中文公众号文章。

## 原文信息

**标题**: {title}
**来源**: {source_url}

**原文内容**:
{source_content[:4000]}

## 输出要求

请输出 JSON 格式:
{{
  "title": "吸引人的中文标题（不要照搬原标题）",
  "content": "完整的 markdown 格式文章（800-1500字）",
  "summary": "100字以内摘要",
  "tags": ["标签1", "标签2", "标签3"],
  "key_points": ["核心要点1", "核心要点2", "核心要点3"]
}}

## 文章结构要求

1. **标题**: 吸引人且准确，带 emoji
2. **导语**: 2-3句话概括核心事件，引发兴趣
3. **核心要点**: 3-5个关键点，带数据支撑，使用表格
4. **深度分析**: 行业背景、对比分析、影响解读
5. **启示总结**: 对读者的建议（管理者视角 + 从业者视角）
6. **结语**: 引发思考的收尾

## 写作风格

- 专业但不晦涩
- 有观点但不偏激  
- 适当使用 emoji 增强可读性
- 数据可视化（表格）
- 中文表达，避免翻译腔

请直接输出 JSON，不要包含 markdown 代码块标记。"""
        
        return prompt
    
    def generate_title_variants(self, topic: str) -> List[str]:
        """生成标题变体"""
        return [
            f"深度解读：{topic}",
            f"{topic} - 你必须知道的事",
            f"从{topic}看行业趋势"
        ]

if __name__ == "__main__":
    generator = LLMGenerator()
    print("✅ 内置 LLM 生成器已配置")
    print("   使用方式：通过 OpenClaw 内置 AI 直接生成")
