---
name: wechat-article-optimizer
description: 微信公众号文章创作优化技能。包括标题规范、排版标准、封面生成、内容结构、多信息源整合等完整工作流。Use when creating or optimizing WeChat official account articles, especially for AI/tech news content.
---

# 微信公众号文章优化技能

## 快速开始

创建一篇优化的公众号文章：

1. **热点获取** → 使用 trend_monitor 获取最新AI资讯
2. **多源整合** → 参考 [references/research-guide.md](references/research-guide.md) 收集至少3个信息源
3. **标题生成** → 遵循 [references/title-guidelines.md](references/title-guidelines.md) 
4. **封面生成** → 使用 image_generate 生成主题相关封面
5. **内容创作** → 按照 [references/content-template.md](references/content-template.md) 结构撰写
6. **排版优化** → 应用 [references/styling-guide.md](references/styling-guide.md) 样式规范

## 核心规范

### 标题要求
- ❌ 禁止使用 emoji 和特殊字符（🔥、✅、🎉 等）
- 📏 长度控制在 16-20 个汉字
- 🎯 要有悬念感、冲突感或数字冲击力
- ✅ 示例："Anthropic硬刚五角大楼，OpenAI罕见倒戈"

### 封面要求
- 🎨 必须 AI 生成，与文章主题强相关
- 📐 建议尺寸 900x500px
- 🖼️ 提示词模板见 [references/cover-prompts.md](references/cover-prompts.md)

### 内容结构
- 📰 引言开头（无重复标题）
- 📊 3-5 个章节，每节有小标题
- 💬 引文使用卡片式高亮
- 📝 段落间距 30px，行高 2.0
- 🔗 文末标注多信息源

### ⚠️ 格式一致性（重要）
**必须与之前文章保持格式一致！**

- 段落样式：`font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;`
- 小标题按章节类型使用不同颜色（红色/青色/紫色/绿色/橙色）
- 引文卡片：黄色背景 + 黄色左边框
- 详见 [references/styling-guide.md](references/styling-guide.md)

### 内容聚焦原则
- **一篇文章只讲一个核心主题**
- 删除与主线关联不大的内容
- 避免强行合并多个无关事件

## 完整工作流

```
热点获取 → 多源研究 → 标题拟定 → 封面生成 → 内容撰写 → 排版优化 → 发布
```

详细步骤见 [references/workflow.md](references/workflow.md)

## 参考资料

| 文件 | 用途 |
|------|------|
| [references/title-guidelines.md](references/title-guidelines.md) | 标题创作规范与示例 |
| [references/styling-guide.md](references/styling-guide.md) | 排版样式标准 |
| [references/cover-prompts.md](references/cover-prompts.md) | 封面图生成提示词 |
| [references/content-template.md](references/content-template.md) | 文章结构模板 |
| [references/research-guide.md](references/research-guide.md) | 多信息源整合方法 |
| [references/workflow.md](references/workflow.md) | 完整工作流程 |

## 常见错误

1. **标题重复** → 正文不要用 h1 重复标题，用引言开头
2. **中文乱码** → JSON 编码使用 `ensure_ascii=False`
3. **封面不相关** → 必须用 AI 生成主题相关封面
4. **信息源单一** → 至少整合 3 个不同来源
5. **内容分散** → 一篇文章只讲一个核心主题，删除无关内容
6. **格式不一致** → 必须与之前文章保持相同 HTML 样式

## 搜索 API 更新（2026-03-03）

**Brave Search API 因网络问题已停用**，切换至 **多源数据流**：

### 数据流 v2.0
```
RSS监控 → HN搜索 → 素材整合 → 内容生成
```

### 新工具链
```bash
# 1. RSS聚合监控（TechCrunch/The Verge/MIT TR/Wired）
python3 scripts/rss_monitor.py

# 2. Hacker News搜索
python3 scripts/hn_search.py "OpenAI Anthropic Google AI"

# 3. 海外内容翻译
python3 scripts/translate_article.py https://example.com/article

# 4. 自动新闻收集（整合上述来源）
python3 scripts/collect_ai_news.py
```

### 验证案例
**2026-03-03 成功验证**：使用RSS+HN双源获取素材，生成《ChatGPT卸载量激增295%》文章，完整流程跑通。

### 工具脚本位置
- `scripts/rss_monitor.py` - RSS聚合监控
- `scripts/hn_search.py` - HN Algolia搜索
- `scripts/collect_ai_news.py` - 自动收集整理
- `scripts/translate_article.py` - 海外内容翻译改写
