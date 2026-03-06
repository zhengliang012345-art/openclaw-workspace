#!/usr/bin/env python3
"""
将 Markdown 文章转换为微信公众号 HTML 格式
对齐之前的文章格式
"""

def md_to_wechat_html(md_content):
    """Convert markdown to WeChat HTML with proper styling"""
    
    lines = md_content.split('\n')
    html_parts = []
    
    # 跳过主标题（公众号标题单独设置）
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        
        # 跳过空行
        if not line:
            i += 1
            continue
        
        # 跳过主标题
        if line.startswith('# ') and not line.startswith('## '):
            i += 1
            continue
        
        # 二级标题 - 带背景色和左边框
        if line.startswith('## '):
            title = line[3:].strip()
            # 根据标题内容选择颜色
            color = '#4ecdc4'  # 默认青色
            if '事件' in title or '回顾' in title:
                color = '#ff6b6b'  # 红色
            elif '忧虑' in title or '对抗' in title:
                color = '#6c5ce7'  # 紫色
            elif '反思' in title or '反应' in title:
                color = '#00b894'  # 绿色
            elif '科幻' in title or '威胁' in title:
                color = '#e17055'  # 橙色
            
            html_parts.append(f'<h2 style="font-size:16px;font-weight:bold;margin:30px 0 15px 0;color:#333;background:#f5f5f5;padding:10px;border-left:4px solid {color};">📰 {title}</h2>')
            i += 1
            continue
        
        # 三级标题
        if line.startswith('### '):
            title = line[4:].strip()
            html_parts.append(f'<h3 style="font-size:15px;font-weight:bold;margin:25px 0 12px 0;color:#333;">{title}</h3>')
            i += 1
            continue
        
        # 分隔线
        if line.startswith('---'):
            html_parts.append('<hr style="border:none;border-top:1px dashed #ddd;margin:30px 0;"/>')
            i += 1
            continue
        
        # 引用块
        if line.startswith('> '):
            text = line[2:].strip()
            html_parts.append(f'<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;padding:15px;background:#fff3cd;border-radius:8px;border-left:4px solid #ffc107;"><strong>"{text}"</strong></p>')
            i += 1
            continue
        
        # 列表项
        if line.startswith('- ') or line.startswith('* '):
            text = line[2:].strip()
            # 检查是否是链接
            if '[' in text and '](' in text:
                import re
                text = re.sub(r'\[(.+?)\]\((.+?)\)', r'<a href="\2" style="color:#007bff;text-decoration:none;">\1</a>', text)
            html_parts.append(f'<p style="font-size:15px;line-height:2;margin:0 0 10px 0;color:#333;">• {text}</p>')
            i += 1
            continue
        
        # 来源标注行
        if line.startswith('📚') or line.startswith('📌'):
            if '信息来源' in line or '来源' in line:
                # 收集所有来源行
                sources = []
                while i < len(lines) and (lines[i].strip().startswith('- ') or '[' in lines[i]):
                    src_line = lines[i].strip()
                    if src_line.startswith('- '):
                        src_line = src_line[2:]
                    # 提取链接文本
                    import re
                    src_line = re.sub(r'\[(.+?)\]\((.+?)\)', r'\1', src_line)
                    sources.append(src_line)
                    i += 1
                
                if sources:
                    html_parts.append('<hr style="border:none;border-top:1px solid #eee;margin:30px 0;"/>')
                    html_parts.append(f'<p style="font-size:13px;line-height:1.8;margin:0;color:#999;text-align:center;"><strong>信息来源：</strong>{" / ".join(sources)}</p>')
                continue
            else:
                # 互动结尾
                text = line[2:].strip() if len(line) > 2 else line
                html_parts.append(f'<p style="font-size:16px;line-height:2;margin:0 0 15px 0;color:#1a1a1a;text-align:center;font-weight:bold;">📌 {text}</p>')
                i += 1
                continue
        
        # 处理加粗 **text**
        import re
        line = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', line)
        
        # 处理链接 [text](url)
        line = re.sub(r'\[(.+?)\]\((.+?)\)', r'<a href="\2" style="color:#007bff;text-decoration:none;">\1</a>', line)
        
        # 普通段落
        html_parts.append(f'<p style="font-size:15px;line-height:2;margin:0 0 20px 0;color:#333;">{line}</p>')
        i += 1
    
    return '\n'.join(html_parts)


if __name__ == '__main__':
    import sys
    
    # 读取文章
    with open('/root/.openclaw/workspace/articles/ai-agent-retaliation-2026-03-03.md', 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # 转换为 HTML
    html = md_to_wechat_html(md_content)
    
    # 保存
    output_path = '/root/.openclaw/workspace/articles/ai-agent-retaliation-2026-03-03.html'
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f'✅ HTML 已生成: {output_path}')
    print(f'字数: {len(html)}')
