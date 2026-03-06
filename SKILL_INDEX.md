# Skill 文档索引

> 本文档整理了 OpenClaw 系统中所有可用的 Skills，包括系统内置、第三方安装和自定义 Skills。
> 
> **最后更新**: 2026-03-04

---

## 📚 目录

1. [内容创作 Skills](#内容创作-skills)
2. [信息获取 Skills](#信息获取-skills)
3. [媒体处理 Skills](#媒体处理-skills)
4. [社交通讯 Skills](#社交通讯-skills)
5. [开发工具 Skills](#开发工具-skills)
6. [生活服务 Skills](#生活服务-skills)
7. [系统管理 Skills](#系统管理-skills)

---

## 内容创作 Skills

### wechat-article-optimizer
**微信公众号文章创作优化**

- **路径**: `/root/.openclaw/workspace/skills/wechat-article-optimizer/`
- **描述**: 完整的公众号文章创作工作流，包括标题规范、排版标准、封面生成、多信息源整合
- **核心功能**:
  - 热点获取与多源整合
  - AI生成封面图
  - 标准化HTML排版
  - 微信公众号自动上传
- **定时任务**: 每日 10:00 自动生成文章
- **参考文档**:
  - `SKILL.md` - 主文档
  - `references/title-guidelines.md` - 标题规范
  - `references/styling-guide.md` - 排版样式
  - `references/cover-prompts.md` - 封面生成提示词
  - `references/content-template.md` - 文章结构模板
  - `references/research-guide.md` - 多源整合方法

### xiaohongshu-publisher
**小红书自动发布**

- **路径**: `/root/.openclaw/workspace/skills/xiaohongshu-publisher/`
- **描述**: 将公众号内容自动适配并发布到小红书
- **核心功能**:
  - 内容改写适配小红书风格
  - 图片处理
  - 标签自动生成
  - 多平台分发

---

## 信息获取 Skills

### web-search (bytedance-agentkit)
**网络搜索**

- **路径**: `/root/.openclaw/workspace/skills/bytedance-agentkit/web-search/`
- **描述**: 使用内置 web_search 函数进行网页搜索
- **用法**: `python scripts/web_search.py "query"`
- **状态**: ⚠️ 依赖火山引擎SDK，当前待配置

### link-reader (bytedance-agentkit)
**链接内容读取**

- **路径**: `/root/.openclaw/workspace/skills/bytedance-agentkit/link-reader/`
- **描述**: 读取网页、PDF或抖音视频内容
- **用法**: `python scripts/link_reader.py "url1" "url2"`

### deepsearch (bytedance-agentkit)
**深度研究**

- **路径**: `/root/.openclaw/workspace/skills/bytedance-agentkit/deepsearch/`
- **描述**: 对复杂主题进行多轮迭代的网络搜索和综合分析
- **依赖**: web-search skill
- **注意**: 工作流描述文档，无执行脚本

### agent-browser
**浏览器自动化**

- **路径**: `/root/.openclaw/workspace/skills/agent-browser/`
- **系统路径**: `/usr/lib/node_modules/openclaw/skills/tmux/`
- **描述**: Rust-based headless browser，支持页面导航、点击、输入、截图
- **核心功能**:
  - 网页抓取（动态内容）
  - 自动化操作
  - 页面快照

### rss_monitor (自定义脚本)
**RSS聚合监控**

- **路径**: `/root/.openclaw/workspace/scripts/rss_monitor.py`
- **描述**: 监控多个科技媒体RSS源
- **信源**:
  - TechCrunch AI
  - The Verge AI
  - MIT Technology Review
  - Wired AI

### hn_search (自定义脚本)
**Hacker News搜索**

- **路径**: `/root/.openclaw/workspace/scripts/hn_search.py`
- **描述**: 使用 HN Algolia API 搜索AI相关新闻
- **特点**: 无需API Key，免费使用

### collect_ai_news (自定义脚本)
**AI新闻自动收集**

- **路径**: `/root/.openclaw/workspace/scripts/collect_ai_news.py`
- **增强版**: `collect_ai_news_enhanced.py`
- **描述**: 整合HN+RSS多源，自动去重，生成报告
- **信源** (增强版):
  - Hacker News
  - 机器之心
  - 量子位
  - PaperWeekly
  - AI科技评论
  - 新智元
  - InfoQ AI
  - TechCrunch AI
  - The Verge AI

---

## 媒体处理 Skills

### image-generate
**图片生成**

- **路径**: `/root/.openclaw/workspace/skills/image-generate/`
- **描述**: 使用火山引擎Ark API生成图片
- **模型**: doubao-seedream-4-5-251128
- **用法**: `python scripts/image_generate.py "prompt"`
- **认证**: ARK_API_KEY 环境变量

### video-generate (bytedance-agentkit)
**视频生成**

- **路径**: `/root/.openclaw/workspace/skills/video-generate/`
- **描述**: 根据文字描述生成视频
- **用法**: `python scripts/video_generate.py "filename" "prompt" [first_frame]`
- **依赖**: 火山引擎SDK

### image-video-gen (bytedance-agentkit)
**图片+视频生成工作流**

- **路径**: `/root/.openclaw/workspace/skills/bytedance-agentkit/image-video-gen/`
- **描述**: 根据文字描述生成图片和视频的完整工作流
- **依赖**: web-search, image-generate, video-generate

### openai-image-gen
**OpenAI图片生成**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/openai-image-gen/`
- **描述**: 使用DALL-E生成图片
- **状态**: 需配置OpenAI API Key

### openai-whisper / openai-whisper-api
**语音转文字**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/openai-whisper/`
- **描述**: 本地或API方式语音转录

### video-frames
**视频帧提取**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/video-frames/`
- **描述**: 从视频中提取帧序列

---

## 社交通讯 Skills

### github
**GitHub交互**

- **路径**: `/root/.openclaw/workspace/skills/github/`
- **系统路径**: `/usr/lib/node_modules/openclaw/skills/github/`
- **描述**: 使用`gh` CLI进行GitHub操作
- **功能**: Issues, PRs, CI runs, API查询

### moltbook
**AI社交网络**

- **路径**: `/root/.openclaw/workspace/skills/moltbook/`
- **描述**: AI Agent的社交网络，支持发帖、评论、投票

### discord
**Discord集成**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/discord/`
- **描述**: Discord消息发送和频道管理

### slack
**Slack集成**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/slack/`
- **描述**: Slack消息和工作流

### imsg
**iMessage集成**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/imsg/`
- **描述**: macOS iMessage发送（仅Mac）

---

## 开发工具 Skills

### tmux
**Tmux远程控制**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/tmux/`
- **描述**: 远程控制tmux会话，发送按键和抓取输出

### coding-agent
**代码生成Agent**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/coding-agent/`
- **描述**: 专门的代码生成和修改Agent

### skill-creator
**Skill开发工具**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/skill-creator/`
- **描述**: 创建和更新AgentSkills的工具

### notion
**Notion集成**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/notion/`
- **描述**: Notion页面和数据库操作

### obsidian
**Obsidian集成**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/obsidian/`
- **描述**: Obsidian笔记管理

---

## 生活服务 Skills

### weather
**天气查询**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/weather/`
- **描述**: 获取当前天气和预报（无需API Key）

### spotify-player
**Spotify控制**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/spotify-player/`
- **描述**: 控制Spotify播放

### food-order
**外卖订购**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/food-order/`
- **描述**: 外卖平台自动化订购

### local-places
**本地场所查询**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/local-places/`
- **描述**: 查询餐厅、商店等本地信息

---

## 系统管理 Skills

### model-usage
**模型使用监控**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/model-usage/`
- **描述**: 监控和记录AI模型使用情况

### session-logs
**会话日志管理**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/session-logs/`
- **描述**: 会话历史记录和分析

### sag
**语音合成**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/sag/`
- **描述**: ElevenLabs TTS语音合成
- **功能**: 语音故事讲述

### sherpa-onnx-tts
**本地TTS**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/sherpa-onnx-tts/`
- **描述**: 本地语音合成（无需网络）

### summarize
**文本摘要**

- **系统路径**: `/usr/lib/node_modules/openclaw/skills/summarize/`
- **描述**: 长文本自动摘要

---

## 字节跳动生态 Skills

### veadk-skills / veadk-go-skills
**VeADK集成**

- **路径**: `/root/.openclaw/workspace/skills/veadk-skills/`
- **描述**: 字节跳动VeADK相关功能
- **注意**: 需配置字节内部环境

### tos-file-access
**火山引擎TOS存储**

- **路径**: `/root/.openclaw/workspace/skills/bytedance-agentkit/tos-file-access/`
- **描述**: 上传文件到TOS，从URL下载文件

### skills-registration / skills-download
**AgentKit技能管理**

- **路径**: `/root/.openclaw/workspace/skills/bytedance-agentkit/`
- **描述**: 注册和下载AgentKit技能

---

## 🛠️ 自定义脚本工具

除上述Skills外，workspace中还包含以下自定义脚本：

| 脚本 | 路径 | 功能 |
|------|------|------|
| hn_search.py | `scripts/hn_search.py` | HN新闻搜索 |
| rss_monitor.py | `scripts/rss_monitor.py` | RSS监控 |
| collect_ai_news.py | `scripts/collect_ai_news.py` | AI新闻收集 |
| collect_ai_news_enhanced.py | `scripts/collect_ai_news_enhanced.py` | 增强版新闻收集 |
| translate_article.py | `scripts/translate_article.py` | 文章翻译改写 |
| md_to_wechat.py | `scripts/md_to_wechat.py` | Markdown转微信HTML |
| tiktok_downloader.py | `scripts/tiktok_downloader.py` | TikTok视频下载 |
| tiktok_link_extractor.py | `scripts/tiktok_link_extractor.py` | TikTok链接提取 |
| douyin_downloader.py | `scripts/douyin_downloader.py` | 抖音视频下载 |

---

## 📖 使用建议

### 内容创作工作流

```
1. 信息收集
   └─ collect_ai_news_enhanced.py (多源RSS+HN)
   
2. 文章创作
   └─ wechat-article-optimizer skill
   
3. 封面生成
   └─ image-generate skill
   
4. 多平台发布
   ├─ 微信公众号 (wechat-article-optimizer)
   └─ 小红书 (xiaohongshu-publisher)
```

### 定时任务配置

| 时间 | 任务 | 使用Skill/脚本 |
|------|------|---------------|
| 10:00 | 每日AI文章生成 | wechat-article-optimizer + collect_ai_news_enhanced.py |
| 14:10 | 每日AI新闻整理 | collect_ai_news_enhanced.py |
| 17:00 | 工作日效率提升 | - |
| 17:30 | OpenClaw创新探索 | web-search, agent-browser |
| 周五19:00 | 每周文章数据复盘 | - |

---

## 🔧 待配置Skills

以下Skills需要额外配置才能使用：

1. **火山引擎相关** (veadk-skills, video-generate)
   - 需配置字节内部PyPI源
   - 需安装 `volcenginesdkarkruntime`

2. **OpenAI相关** (openai-image-gen, openai-whisper)
   - 需配置 `OPENAI_API_KEY`

3. **Brave Search** (web-search)
   - 原配置已停用
   - 已切换至HN+RSS方案

---

*本文档由OpenClaw自动生成，如有更新请同步修改。*
