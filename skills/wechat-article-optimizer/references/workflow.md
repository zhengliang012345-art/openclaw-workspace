# 公众号文章创作完整工作流

## 阶段一：准备（10分钟）

### 1.1 热点获取（新数据流）

**方式一：RSS聚合监控（推荐）**
```bash
# 监控多个科技媒体RSS
python3 scripts/rss_monitor.py
```

**监控源**：
- TechCrunch AI
- The Verge AI
- MIT Technology Review
- Wired AI

**方式二：Hacker News搜索**
```bash
# 搜索HN热点
python3 scripts/hn_search.py "OpenAI Anthropic Google AI"
```

**方式三：海外内容翻译**
```bash
# 抓取并翻译海外优质文章
python3 scripts/translate_article.py https://example.com/article
```

**输出**：热点列表（标题、来源、URL）

**筛选标准**：
- 时效性强（24小时内）
- 有冲突/争议
- AI/科技相关
- 适合中文读者

**最佳实践**：
- RSS获取宏观趋势（4-6条）
- HN搜索补充社区讨论（3-5条）
- 两者交叉验证，选择最具冲突性的主题

### 1.2 多源研究

```bash
# 对选定热点深入研究
# 参考: references/research-guide.md
```

**必做**：
- [ ] 阅读核心报道（TechCrunch/The Verge等）
- [ ] 查找官方声明（公司官网/高管社交媒体）
- [ ] 寻找补充视角（财经媒体/分析师观点）
- [ ] 交叉验证关键事实

**输出**：3-5个信息源链接 + 关键要点摘要

---

## 阶段二：创作（20分钟）

### 2.1 标题拟定

**参考**: `references/title-guidelines.md`

**检查清单**：
- [ ] 无 emoji/特殊字符
- [ ] 16-20字
- [ ] 有冲突/悬念/数字
- [ ] 读完想点进去

**示例**：
```
原文：Pentagon moves to designate Anthropic as supply-chain risk
初拟：五角大楼将Anthropic列为风险 ❌（平淡、太长）
优化：Anthropic硬刚五角大楼，OpenAI罕见倒戈 ✅
```

### 2.2 封面生成

**参考**: `references/cover-prompts.md`

```bash
cd /root/.openclaw/workspace/skills/image-generate
python scripts/image_generate.py "提示词"
```

**提示词模板**：
```
A dramatic illustration of [主题], 
featuring [左侧元素] on the left, 
facing [右侧元素] on the right, 
with [连接/冲突元素] between them, 
cinematic lighting, professional editorial style, 
clean modern design, 16:9 aspect ratio
```

### 2.3 内容撰写

**参考**: `references/content-template.md`

**结构**：
1. 引言（钩子）
2. 事件回顾
3. 冲突核心
4. 各方反应
5. 深层分析
6. 互动结尾

**写作要点**：
- 用讲故事的方式，不是流水账
- 每段不要太长（手机阅读友好）
- 关键引文用卡片高亮
- 段落间留白充足

---

## 阶段三：优化（10分钟）

### 3.1 排版优化

**参考**: `references/styling-guide.md`

**必做**：
- [ ] 添加段落间距（30px）
- [ ] 小标题加背景和左边框
- [ ] 引文使用卡片样式
- [ ] 章节间加分隔线
- [ ] 结尾加互动问题
- [ ] 文末标注信息源

### 3.2 技术检查

**编码检查**：
- [ ] JSON 使用 `ensure_ascii=False`
- [ ] 中文正常显示，无转义

**格式检查**：
- [ ] 标题无特殊字符
- [ ] 封面图已生成并上传
- [ ] 内容长度1000-1500字

---

## 阶段四：发布（5分钟）

### 4.1 创建草稿

```bash
python auto_workflow.py draft --index 1
```

### 4.2 微信后台检查

1. 登录 https://mp.weixin.qq.com/
2. 进入「内容与互动」→「草稿箱」
3. 检查：
   - [ ] 标题正常显示
   - [ ] 中文无乱码
   - [ ] 排版美观
   - [ ] 封面图契合主题

### 4.3 手动发布

- 添加或调整封面图（可选）
- 选择发布时间（立即/定时）
- 点击发布

---

## 时间分配

| 阶段 | 时间 | 占比 |
|------|------|------|
| 准备 | 10分钟 | 20% |
| 创作 | 20分钟 | 40% |
| 优化 | 10分钟 | 20% |
| 发布 | 5分钟 | 10% |
| 缓冲 | 5分钟 | 10% |
| **总计** | **50分钟** | **100%** |

---

## 常见问题处理

### 问题：标题被截断
**解决**：缩短至16字以内，删除副标题

### 问题：中文乱码
**解决**：JSON编码添加 `ensure_ascii=False`

### 问题：封面不相关
**解决**：重新生成AI封面，确保提示词包含主题关键词

### 问题：排版太挤
**解决**：增加段落间距至30px，添加更多分隔线

### 问题：信息源单一
**解决**：返回阶段1.2，补充至少2个不同视角的来源

---

## 相关工具路径

| 工具 | 路径 | 用途 |
|------|------|------|
| RSS监控 | `scripts/rss_monitor.py` | 获取TechCrunch等RSS新闻 |
| HN搜索 | `scripts/hn_search.py` | Hacker News Algolia搜索 |
| 新闻收集 | `scripts/collect_ai_news.py` | 自动收集整理新闻 |
| 文章翻译 | `scripts/translate_article.py` | 海外内容翻译改写 |
| 微信上传 | `projects/content-pipeline/src/wechat_api.py` | 公众号草稿创建 |

## 持续优化

每次发布后记录：
- 阅读量
- 点赞数
- 评论数
- 用户反馈
- 信息源效果（RSS vs HN vs 翻译）

根据数据调整：
- 标题风格
- 内容长度
- 发布时间
- 话题选择
- 信息源组合策略
