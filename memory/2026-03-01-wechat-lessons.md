# 微信公众号文章发布经验总结

## 日期：2026-03-01

---

## 📌 今日问题回顾

### 问题1：定时任务执行后，文章未出现在公众号草稿箱

**原因**：
- 定时任务（每日AI文章生成）成功执行，生成了文章内容和封面图
- 但**没有自动上传到微信公众号**
- 之前的代码流程中缺少微信上传步骤

**解决方案**：
- 手动使用 `wechat_api.py` 上传文章
- 命令路径：`/root/.openclaw/workspace/projects/content-pipeline/`
- 需要正确的 AppID 和 AppSecret（已配置在 `config/automation.json`）

---

### 问题2：文章末尾出现冗余内容

**错误格式**：
```markdown
---

**排版说明：**
- 段落间距：30px
- 小标题背景色：#f5f5f5，左边框...
- ...
```

**正确格式**：
```markdown
---

**信息来源：** xxx  
**封面图片：** AI生成
```

**教训**：
- Markdown 源文件不应包含 CSS/排版说明
- 这些说明只在开发参考文档中存在
- 实际文章内容只需要信息来源和封面说明

---

### 问题3：互动结尾格式不一致

**错误格式**（带选项列表）：
```markdown
## 🗣️ 互动话题

📌 **你怎么看？**

A. 应该，道德底线不可妥协  
B. 不应该，商业公司不该选边站  
C. 视具体情况而定

欢迎在评论区留下你的观点 👇
```

**正确格式**（简洁版）：
```markdown
**📌 你怎么看？科技公司应该有权利拒绝政府的不道德要求吗？欢迎在评论区讨论！**
```

**教训**：
- 简洁的单行格式更适合微信公众号
- 避免过多的层级结构

---

### 问题4：HTML 排版格式不正确

**错误做法**：
- 简单地将 Markdown 转换为 HTML 标签
- 没有应用公众号特有的样式

**正确做法**：
- 必须使用带 `style` 属性的 HTML 标签
- 段落：`style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;"`
- 小标题：`style="font-size:16px;font-weight:bold;margin:30px 0 15px 0;color:#333;background:#f5f5f5;padding:10px;border-left:4px solid #4ecdc4;"`
- 引文卡片：`style="padding:15px;background:#fff3cd;border-radius:8px;border-left:4px solid #ffc107;"`

**参考文档**：
- `/root/.openclaw/workspace/skills/wechat-article-optimizer/references/styling-guide.md`

---

## ✅ 正确的文章上传流程

```python
# 1. 读取 HTML 文件（必须是带样式的 HTML）
with open('article.html', 'r') as f:
    html_content = f.read()

# 2. 创建发布器
publisher = WeChatPublisher('config/automation.json')

# 3. 发布文章
success, msg = publisher.publish_article(
    title='文章标题',
    content=html_content,  # 必须是带样式的 HTML
    thumb_image_path='cover.png',
    author='AI前线',
    auto_publish=False  # False = 只创建草稿
)
```

---

## 📁 相关文件位置

| 文件 | 路径 |
|------|------|
| 微信API模块 | `/root/.openclaw/workspace/projects/content-pipeline/src/wechat_api.py` |
| 配置文件 | `/root/.openclaw/workspace/projects/content-pipeline/config/automation.json` |
| 排版指南 | `/root/.openclaw/workspace/skills/wechat-article-optimizer/references/styling-guide.md` |
| 内容模板 | `/root/.openclaw/workspace/skills/wechat-article-optimizer/references/content-template.md` |
| HTML格式示例 | `/root/.openclaw/workspace/article_anthropic_html.html` |

---

## 🔧 待优化事项

### 1. 自动化流程改进
当前定时任务只生成内容，不自动上传。建议：
- 在 `auto_workflow.py` 中添加微信上传步骤
- 或者创建一个新的定时任务专门负责上传

### 2. HTML 模板标准化
创建可复用的 HTML 模板：
- 段落模板
- 小标题模板（不同颜色）
- 引文卡片模板（不同颜色）
- 分隔线模板
- 互动结尾模板

### 3. Markdown → HTML 自动转换
开发一个转换脚本，自动将 Markdown 转换为带样式的 HTML：
```bash
python md_to_wechat_html.py input.md output.html
```

---

## 💡 关键检查清单

发布前检查：
- [ ] 文章内容已删除排版说明
- [ ] 互动结尾使用简洁格式
- [ ] HTML 包含正确的 style 属性
- [ ] 封面图已生成且路径正确
- [ ] 微信 API 配置正确（AppID/AppSecret）
- [ ] 成功获取 access_token
- [ ] 草稿创建成功

---

## 📞 紧急修复命令

如果定时任务执行后文章未上传：

```bash
cd /root/.openclaw/workspace/projects/content-pipeline

# 手动上传文章
python3 -c "
import sys
sys.path.insert(0, 'src')
from wechat_api import WeChatPublisher

with open('/root/.openclaw/workspace/article_xxx_html.html', 'r') as f:
    html = f.read()

publisher = WeChatPublisher('config/automation.json')
publisher.publish_article(
    title='文章标题',
    content=html,
    thumb_image_path='/root/.openclaw/workspace/cover.png',
    author='AI前线',
    auto_publish=False
)
"
```

---

**记录人**：AI助手  
**日期**：2026-03-01
