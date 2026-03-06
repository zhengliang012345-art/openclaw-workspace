# HEARTBEAT.md

## 定时任务检查点
- 每日AI新闻整理任务 - 下午14:10自动执行
  - 使用 memory/ai-news-sent.json 记录已发送的新闻标题和链接
  - 抓取新闻后与已发送列表对比，过滤重复内容
  - 只发送当天的新新闻
  - **每条新闻需附带原文链接**
  - **arXV论文需整理主要内容**（研究背景、核心方法、主要结论）
  - **新闻源不固定**：每次可探索新的来源，不局限于特定网站
  - **搜索API**: 已切换到 Hacker News Algolia API (替代 Brave Search)
    - 脚本位置: `scripts/hn_search.py`
    - 使用方法: `python3 scripts/hn_search.py "query"`
