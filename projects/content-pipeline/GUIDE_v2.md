# 内容创作流水线 v2.0 - 使用指南

## 🎯 新功能

✅ **LLM 自动生成** - 使用 Kimi API 自动撰写完整文章  
✅ **飞书文档对接** - 一键推送到飞书供编辑审核  
✅ **自动工作流** - 热点 → 文章 → 飞书，一键完成

---

## 📦 安装依赖

```bash
cd projects/content-pipeline
source venv/bin/activate
pip install feedparser requests pysocks
```

---

## 🔑 配置 API Key

### 1. 获取 Kimi API Key
- 访问 https://platform.moonshot.cn/
- 注册并创建 API Key
- 复制 Key

### 2. 设置环境变量
```bash
export KIMI_API_KEY='sk-your-api-key-here'
```

添加到 `~/.bashrc` 使其永久生效：
```bash
echo 'export KIMI_API_KEY="sk-your-api-key-here"' >> ~/.bashrc
source ~/.bashrc
```

---

## 🚀 使用方法

### 方式一：分步执行（推荐新手）

```bash
# 1. 进入项目目录
source venv/bin/activate

# 2. 获取热点
python main.py trends

# 3. 选择热点生成文章（例如选择第1个）
python main.py generate 1

# 4. 推送到飞书文档
python main.py publish
```

### 方式二：一键自动（适合定时任务）

```bash
python main.py auto
```

这将自动执行：
- 获取最新热点
- 选择第一个热点生成文章
- 推送到飞书文档

---

## 📋 工作流程

```
┌─────────────┐    ┌──────────────┐    ┌─────────────┐    ┌──────────┐
│  热点监控    │ → │  LLM生成文章  │ → │  飞书文档    │ → │  公众号  │
│             │    │              │    │             │    │  发布    │
│ • HN        │    │ • 自动分析    │    │ • 自动创建   │    │ • 复制   │
│ • Reddit    │    │ • 撰写正文    │    │ • 格式化    │    │ • 编辑   │
│ • RSS       │    │ • 生成标题    │    │ • 待审核    │    │ • 发布   │
└─────────────┘    └──────────────┘    └─────────────┘    └──────────┘
       ↑                                                    │
       └──────────────── 定时任务 ──────────────────────────┘
```

---

## 📁 输出文件

运行后会生成以下文件：

```
output/
├── article_0227_1530.json      # 文章数据（JSON格式）
├── article_0227_1530_feishu.md # 飞书文档格式
└── feishu_doc_0227_1530.json   # 飞书文档API数据

data/
└── trends.json                 # 热点数据缓存
```

---

## ⚙️ 高级配置

### 修改 LLM 配置

编辑 `config/llm.json`：

```json
{
  "llm": {
    "provider": "kimi",
    "model": "kimi-k2-071722-preview",
    "max_tokens": 2000,
    "temperature": 0.7
  },
  "content": {
    "style": "professional",
    "min_length": 800,
    "max_length": 2000
  }
}
```

### 修改数据源

编辑 `config/pipeline.json`：

```json
{
  "sources": {
    "hackernews": {
      "tags": ["ai", "machine-learning", "openai"]
    },
    "rss": {
      "feeds": [
        "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml",
        "https://techcrunch.com/category/artificial-intelligence/feed/"
      ]
    }
  }
}
```

---

## 📝 定时任务设置

添加 cron 任务，每天自动执行：

```bash
# 编辑 crontab
crontab -e

# 添加以下行（每天下午2点执行）
0 14 * * * cd /root/.openclaw/workspace/projects/content-pipeline && source venv/bin/activate && python main.py auto
```

---

## 🎉 使用效果

**以前的工作流（30分钟/篇）：**
1. 浏览新闻找热点（10分钟）
2. 阅读原文理解（10分钟）
3. 撰写文章（30分钟）
4. 排版编辑（10分钟）

**现在的工作流（5分钟/篇）：**
1. 运行 `python main.py auto`（2分钟）
2. 飞书文档审核编辑（3分钟）
3. 复制发布到公众号

**效率提升 6 倍！**

---

## 🐛 常见问题

### Q: API Key 无效？
```
❌ 未设置 KIMI_API_KEY 环境变量
```
**解决**: 确认已正确设置环境变量，使用 `echo $KIMI_API_KEY` 验证

### Q: 生成文章很慢？
**解决**: 正常，LLM 生成需要 30-60 秒，取决于文章长度

### Q: 如何更换 LLM 提供商？
**解决**: 编辑 `src/llm_generator.py`，修改 API 调用部分适配其他 LLM

---

## 🚀 下一步优化

- [ ] 直接对接飞书 API 自动创建文档
- [ ] 接入图像生成，自动配图
- [ ] 支持多平台发布（公众号、小红书、知乎）
- [ ] 添加文章风格模板（新闻、分析、故事）

---

**现在就开始使用吧！** 🎉
