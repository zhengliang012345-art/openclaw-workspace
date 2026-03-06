#!/usr/bin/env python3
"""
Tavily Search API 客户端
文档: https://docs.tavily.com
"""

import os
import sys
import json
import requests
from typing import Optional, List

TAVILY_API_URL = "https://api.tavily.com/search"

def search_tavily(
    query: str,
    api_key: Optional[str] = None,
    search_depth: str = "basic",  # basic 或 advanced
    include_answer: bool = True,
    include_images: bool = False,
    max_results: int = 5
) -> dict:
    """
    使用 Tavily API 进行搜索
    
    Args:
        query: 搜索查询
        api_key: Tavily API Key，如果不提供则从环境变量读取
        search_depth: 搜索深度 (basic/advanced)
        include_answer: 是否包含 AI 生成的摘要
        include_images: 是否包含图片
        max_results: 最大结果数
    
    Returns:
        API 响应字典
    """
    if api_key is None:
        api_key = os.environ.get("TAVILY_API_KEY")
        if not api_key:
            raise ValueError(
                "请提供 API Key 或设置 TAVILY_API_KEY 环境变量\n"
                "获取 API Key: https://tavily.com"
            )
    
    payload = {
        "api_key": api_key,
        "query": query,
        "search_depth": search_depth,
        "include_answer": include_answer,
        "include_images": include_images,
        "max_results": max_results
    }
    
    try:
        response = requests.post(
            TAVILY_API_URL,
            json=payload,
            timeout=30,
            proxies={
                "http": "socks5://127.0.0.1:40000",
                "https": "socks5://127.0.0.1:40000"
            } if os.environ.get("USE_WARP_PROXY") == "1" else None
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.ProxyError as e:
        print(f"代理错误: {e}")
        print("尝试不使用代理...")
        response = requests.post(TAVILY_API_URL, json=payload, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"请求错误: {e}")
        raise

def format_results(results: dict) -> str:
    """格式化搜索结果为易读文本"""
    output = []
    
    # AI 摘要
    if results.get("answer"):
        output.append("=" * 60)
        output.append("🤖 AI 摘要")
        output.append("=" * 60)
        output.append(results["answer"])
        output.append("")
    
    # 搜索结果
    output.append("=" * 60)
    output.append(f"🔍 搜索结果 (共 {len(results.get('results', []))} 条)")
    output.append("=" * 60)
    
    for i, result in enumerate(results.get("results", []), 1):
        output.append(f"\n{i}. {result.get('title', '无标题')}")
        output.append(f"   URL: {result.get('url', 'N/A')}")
        output.append(f"   内容: {result.get('content', '无内容')[:200]}...")
        if result.get('published_date'):
            output.append(f"   发布时间: {result['published_date']}")
    
    return "\n".join(output)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python tavily_search.py '搜索关键词'")
        print("\n请先设置环境变量:")
        print("  export TAVILY_API_KEY='your-api-key'")
        print("\n获取 API Key: https://tavily.com")
        sys.exit(1)
    
    query = sys.argv[1]
    print(f"搜索: {query}\n")
    
    try:
        results = search_tavily(query, search_depth="advanced")
        print(format_results(results))
    except Exception as e:
        print(f"错误: {e}")
        sys.exit(1)
