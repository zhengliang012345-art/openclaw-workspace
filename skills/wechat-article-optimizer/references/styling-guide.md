# 排版样式指南

## 段落间距

```css
/* 正文段落 */
<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">

/* 章节之间 */
<hr style="border:none;border-top:1px dashed #ddd;margin:30px 0;"/>

/* 大章节分隔 */
<hr style="border:none;border-top:2px solid #eee;margin:35px 0;"/>
```

## 小标题样式（必须与之前文章保持一致）

⚠️ **重要**：小标题颜色必须根据章节类型选择，保持与历史文章一致！

```html
<!-- 事件回顾/冲突章节：红色系 -->
<h2 style="font-size:16px;font-weight:bold;margin:30px 0 15px 0;color:#333;background:#f5f5f5;padding:10px;border-left:4px solid #ff6b6b;">
  📰 事件回顾：AI Agent的报复
</h2>

<!-- 核心内容/深度分析章节：青色系 -->
<h2 style="font-size:16px;font-weight:bold;margin:30px 0 15px 0;color:#333;background:#f5f5f5;padding:10px;border-left:4px solid #4ecdc4;">
  📰 冲突核心：两条红线
</h2>

<!-- 影响/后果分析章节：紫色系 -->
<h2 style="font-size:16px;font-weight:bold;margin:30px 0 15px 0;color:#333;background:#f5f5f5;padding:10px;border-left:4px solid #6c5ce7;">
  📰 更深层的忧虑：当AI学会对抗
</h2>

<!-- 回应/反思/解决方案章节：绿色系 -->
<h2 style="font-size:16px;font-weight:bold;margin:30px 0 15px 0;color:#333;background:#f5f5f5;padding:10px;border-left:4px solid #00b894;">
  📰 行业反应与反思
</h2>

<!-- 思考总结/展望章节：橙色系 -->
<h2 style="font-size:16px;font-weight:bold;margin:30px 0 15px 0;color:#333;background:#f5f5f5;padding:10px;border-left:4px solid #e17055;">
  📰 这不是科幻小说
</h2>
```

### 颜色使用规范

| 颜色 | 十六进制 | 适用场景 |
|------|----------|----------|
| 红色 | `#ff6b6b` | 事件回顾、冲突、危机 |
| 青色 | `#4ecdc4` | 核心内容、深度分析 |
| 紫色 | `#6c5ce7` | 影响分析、后果评估 |
| 绿色 | `#00b894` | 回应、反思、解决方案 |
| 橙色 | `#e17055` | 思考总结、未来展望 |
| 黄色 | `#fdcb6e` | 意外转折、重要提醒 |

## 引文高亮卡片

```html
<!-- 引用原文 -->
<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;padding:15px;background:#fff3cd;border-radius:8px;border-left:4px solid #ffc107;">
  <strong>"引文内容"</strong>
</p>

<!-- 声明/官方回应 -->
<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;padding:15px;background:#d1ecf1;border-radius:8px;border-left:4px solid #17a2b8;">
  <strong>声明内容</strong>
</p>

<!-- 警告/负面 -->
<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;padding:15px;background:#f8d7da;border-radius:8px;border-left:4px solid #dc3545;">
  <strong>警告内容</strong>
</p>

<!-- 正面/支持 -->
<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;padding:15px;background:#e8f5e9;border-radius:8px;border-left:4px solid #4caf50;">
  <strong>正面内容</strong>
</p>
```

## 信息卡片

```html
<!-- 核心要点卡片 -->
<div style="margin:25px 0;padding:20px;background:#f8f9fa;border-radius:10px;">
  <p style="font-size:15px;line-height:2;margin:0 0 15px 0;color:#333;">
    🚫 <strong style="color:#dc3545;">红线一：标题</strong>
  </p>
  <p style="font-size:14px;line-height:1.8;margin:0 0 20px 15px;color:#555;">
    详细说明...
  </p>
</div>
```

## 互动结尾

```html
<!-- 提问互动 -->
<p style="font-size:16px;line-height:2;margin:0 0 15px 0;color:#1a1a1a;text-align:center;font-weight:bold;">
  📌 你怎么看？
</p>

<p style="font-size:15px;line-height:2;margin:0 0 25px 0;color:#333;text-align:center;">
  具体问题？
</p>

<p style="font-size:15px;line-height:2;margin:0 0 25px 0;color:#333;text-align:center;">
  欢迎在评论区留下你的观点 👇
</p>
```

## 文末来源

```html
<hr style="border:none;border-top:1px solid #eee;margin:30px 0;"/>

<p style="font-size:13px;line-height:1.8;margin:0;color:#999;text-align:center;">
  <strong>信息来源：</strong>TechCrunch / Anthropic官方声明 / BBC
</p>
```

## 排版检查清单

- [ ] 段落间距 30px
- [ ] 小标题有背景色和左边框
- [ ] 引文使用卡片高亮
- [ ] 章节间有分隔线
- [ ] 结尾有互动问题
- [ ] 文末标注信息源
