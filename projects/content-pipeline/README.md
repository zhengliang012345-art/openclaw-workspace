# 内容创作流水线

自动化内容创作工具，从热点发现到内容生成。

## 📁 项目结构

```
content-pipeline/
├── config/
│   └── pipeline.json       # 配置文件
├── src/
│   ├── trend_monitor.py    # 热点监控模块
│   └── content_generator.py # 内容生成模块
├── data/
│   └── trends.json         # 热点数据存储
├── output/                 # 生成的草稿
├── main.py                 # 主控制脚本
└── README.md              # 本文件
```

## 🚀 快速开始

### 1. 获取热点话题

```bash
cd projects/content-pipeline
python main.py trends
```

这将抓取：
- Hacker News AI 相关热门
- Reddit AI 社区热门帖子
- The Verge、TechCrunch 最新 AI 新闻

### 2. 生成内容草稿

```bash
# 为第1个热点生成公众号文章
python main.py draft 1 wechat

# 为第2个热点生成 Twitter 线程
python main.py draft 2 twitter

# 为第3个热点生成 Markdown
python main.py draft 3 markdown
```

### 3. 查看生成的草稿

草稿保存在 `output/` 目录，格式为 `draft_MMDD_HHMM_<format>.md`

## ⚙️ 配置说明

编辑 `config/pipeline.json` 自定义：

- **数据源**: 添加/删除 RSS 源、Reddit 社区
- **输出格式**: 调整各平台字数限制
- **关键词**: 修改热点筛选条件

## 📊 工作流程

```
┌─────────────┐    ┌──────────────┐    ┌─────────────┐    ┌──────────┐
│  热点监控    │ → │   内容生成    │ → │  人工审核    │ → │  发布    │
│             │    │              │    │             │    │          │
│ • HN        │    │ • 大纲生成    │    │ • 编辑草稿   │    │ • 公众号  │
│ • Reddit    │    │ • 内容润色    │    │ • 事实核查   │    │ • Twitter│
│ • RSS       │    │ • 多平台适配  │    │ • 优化排版   │    │ • 小红书  │
└─────────────┘    └──────────────┘    └─────────────┘    └──────────┘
```

## 🛠️ 后续优化计划

- [ ] 接入 LLM API 自动生成完整文章内容
- [ ] 支持微信公众号自动发布
- [ ] 支持 Twitter/X API 自动发布
- [ ] 添加图片生成功能
- [ ] 定时任务自动执行

## 📝 使用示例

```bash
# 完整工作流程示例
$ python main.py trends
✅ 找到 15 个热点话题

$ python main.py draft 1
✅ 草稿已生成: output/draft_0227_1530_wechat.md

# 然后人工编辑后发布
```

## 🔗 依赖

- Python 3.8+
- requests
- feedparser

安装：
```bash
pip install requests feedparser
```
