---
name: xiaohongshu-publisher
description: 小红书自动发布工具，将公众号内容自动适配并发布到小红书。支持内容改写、图片处理、标签生成，实现一鱼两吃的多平台分发。Use when publishing WeChat articles to Xiaohongshu, or creating Xiaohongshu content from existing articles.
---

# 小红书自动发布器

## 快速开始

将公众号文章发布到小红书：

```bash
# 方式一：完整自动流程
python scripts/xhs_publisher.py publish output/article_0228_1450.json cover.png

# 方式二：分步执行（推荐新手）
python scripts/content_adapter.py  # 适配内容
python scripts/image_processor.py  # 处理图片
# 然后手动在小红书发布
```

## 核心功能

### 1. 内容适配 (`content_adapter.py`)

将公众号长文转为小红书短文：
- ✅ 标题改写（+emoji，更口语化）
- ✅ 正文精简（1000字→300-800字）
- ✅ 自动提取核心看点
- ✅ 生成3-5个相关标签
- ✅ 推荐相关话题

**示例**：
```python
from content_adapter import XHSContentAdapter

adapter = XHSContentAdapter()
result = adapter.adapt({
    "title": "Anthropic硬刚五角大楼",
    "content": "2026年2月27日，一场前所未有的AI冷战..."
})

print(result["title"])      # 💥 Anthropic硬刚五角大楼！
print(result["content"])    # 精简后的小红书正文
print(result["hashtags"])   # ["#AI", "#人工智能", "#热点"]
```

### 2. 图片处理 (`image_processor.py`)

处理图片为小红书尺寸：
- ✅ 横版封面转3:4竖版
- ✅ 生成金句卡片
- ✅ 生成互动引导卡片

**示例**：
```python
from image_processor import XHSImageProcessor

processor = XHSImageProcessor()

# 转换封面
cover = processor.convert_to_xhs_cover("wechat_cover.png")

# 生成文字卡片
card = processor.create_text_card(
    "🤖 AI时代，我们该如何自处？",
    bg_color=(245, 245, 250)
)
```

### 3. 自动发布 (`xhs_publisher.py`)

发布到小红书：

**注意**：由于小红书没有开放API，目前采用"AI辅助+人工确认"模式

```bash
python xhs_publisher.py publish article.json cover.png
```

执行后会：
1. 自动生成小红书内容
2. 自动处理图片
3. 输出发布步骤指南
4. 等待人工完成发布

## 完整工作流

```
公众号文章
    ↓
┌─────────────────┐
│ 1. 内容适配      │
│   • 改写标题     │
│   • 精简正文     │
│   • 生成标签     │
└────────┬────────┘
         ↓
┌─────────────────┐
│ 2. 图片处理      │
│   • 横版转竖版   │
│   • 生成卡片     │
└────────┬────────┘
         ↓
┌─────────────────┐
│ 3. 小红书发布    │
│   • 打开创作者平台│
│   • 上传图片     │
│   • 填写内容     │
│   • 发布笔记     │
└─────────────────┘
```

## 内容规范

### 标题
- 15-25字（含emoji）
- 更口语化、有悬念
- 可加1-2个emoji

### 正文
- 300-800字
- 分段清晰（每段2-3行）
- 结构：导语→核心看点→我的看法→互动

### 标签
- 3-5个标签
- 包含1-2个大标签+垂直标签+长尾标签

详见 [references/content-style-guide.md](references/content-style-guide.md)

## 文件结构

```
xiaohongshu-publisher/
├── scripts/
│   ├── content_adapter.py      # 内容适配器
│   ├── image_processor.py       # 图片处理器
│   └── xhs_publisher.py         # 发布器主入口
├── references/
│   └── content-style-guide.md   # 内容规范指南
└── SKILL.md                     # 本文件
```

## 使用示例

### 示例一：完整流程

```python
# 从公众号文章生成小红书内容
from xhs_publisher import XHSPublisher

publisher = XHSPublisher()

# 公众号文章内容
article = {
    "title": "Musk庭上炮轰OpenAI",
    "content": "2026年2月27日，马斯克在证词中..."
}

# 自动发布
result = publisher.publish_from_wechat_article(
    article, 
    cover_image="cover.png"
)
```

### 示例二：只生成内容

```python
from content_adapter import XHSContentAdapter

adapter = XHSContentAdapter()

# 适配内容
xhs_article = adapter.adapt({
    "title": "公众号原标题",
    "content": "公众号正文..."
})

print("小红书标题：", xhs_article["title"])
print("小红书正文：", xhs_article["content"])
print("标签：", " ".join(xhs_article["hashtags"]))
```

### 示例三：定时任务集成

在每日文章生成任务中，添加：

```python
# 生成公众号文章后，自动准备小红书版本
publisher = XHSPublisher()
publisher.publish_from_wechat_article(article, cover)

# 飞书通知用户：公众号和小红书内容都已准备好
```

## 注意事项

1. **账号安全**
   - 建议使用独立小红书账号
   - 不要频繁发布（每天≤3篇）
   - 避免违规内容

2. **内容质量**
   - 自动生成内容建议人工预览
   - 重要内容建议手动调整
   - 关注用户反馈

3. **平台规则**
   - 遵守小红书社区规范
   - 尊重版权，不搬运他人内容
   - 商业推广需标明

## 未来优化

- [ ] 接入更多AI图片生成模型
- [ ] 实现浏览器全自动发布
- [ ] 添加数据分析功能
- [ ] 支持视频内容转图文

## 相关Skill

- `wechat-article-optimizer` - 公众号文章优化
- `image-generate` - AI图片生成
- `agent-browser` - 浏览器自动化
