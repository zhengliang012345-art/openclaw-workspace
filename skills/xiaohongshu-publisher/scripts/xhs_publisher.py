#!/usr/bin/env python3
"""
小红书自动发布器
使用浏览器自动化发布内容
"""

import json
import time
import os
from typing import List, Dict, Optional

class XHSPublisher:
    """小红书自动发布器"""
    
    def __init__(self):
        self.creator_url = "https://creator.xiaohongshu.com/publish/publish"
        self.publish_log = "data/xhs_publish_log.json"
        os.makedirs(os.path.dirname(self.publish_log), exist_ok=True)
    
    def publish_note(self, title: str, content: str, images: List[str], 
                     hashtags: List[str] = None, topic: str = None) -> Dict:
        """
        发布小红书笔记
        
        Args:
            title: 笔记标题
            content: 笔记正文
            images: 图片路径列表（第1张为封面）
            hashtags: 标签列表
            topic: 话题
        
        Returns:
            {
                "success": bool,
                "note_id": str or None,
                "url": str or None,
                "error": str or None
            }
        """
        
        # 构建发布指令
        publish_task = {
            "action": "publish_xhs_note",
            "params": {
                "title": title,
                "content": content,
                "images": images,
                "hashtags": hashtags or [],
                "topic": topic or "科技数码"
            }
        }
        
        # 保存任务（供agent-browser使用）
        task_file = f"/tmp/xhs_task_{int(time.time())}.json"
        with open(task_file, 'w', encoding='utf-8') as f:
            json.dump(publish_task, f, ensure_ascii=False, indent=2)
        
        print(f"📝 发布任务已创建: {task_file}")
        print("\n⚠️  请使用 agent-browser 完成以下步骤：")
        self._print_manual_steps(publish_task["params"])
        
        return {
            "success": False,  # 需要人工确认
            "note_id": None,
            "url": None,
            "error": "需要人工完成发布（见下方步骤）",
            "task_file": task_file
        }
    
    def _print_manual_steps(self, params: Dict):
        """打印手动发布步骤（供参考）"""
        print("""
┌─────────────────────────────────────────────────────────────┐
│              📱 小红书手动发布步骤                            │
└─────────────────────────────────────────────────────────────┘

1. 打开小红书创作者平台：https://creator.xiaohongshu.com

2. 点击"发布笔记"

3. 上传图片：
""")
        for i, img in enumerate(params["images"], 1):
            print(f"   {i}. {img}")
        
        print(f"""
4. 填写标题：
   {params['title']}

5. 填写正文：
""")
        print(params["content"])
        
        print(f"""
6. 添加标签：
   {' '.join(params['hashtags'])}

7. 添加话题：
   #{params['topic']}

8. 点击"发布"

✅ 发布完成后，请回复我笔记链接，我会记录到发布日志。
        """)
    
    def publish_from_wechat_article(self, wechat_article: Dict, 
                                    cover_image: str) -> Dict:
        """
        从公众号文章自动发布到小红书
        
        Args:
            wechat_article: {
                "title": "标题",
                "content": "正文（HTML）"
            }
            cover_image: 封面图路径
        
        Returns:
            发布结果
        """
        # 导入内容适配器
        from content_adapter import XHSContentAdapter
        from image_processor import XHSImageProcessor
        
        # 适配内容
        adapter = XHSContentAdapter()
        xhs_content = adapter.adapt(wechat_article)
        
        # 处理图片
        processor = XHSImageProcessor()
        images = processor.process_article_images(cover_image, wechat_article.get("content"))
        
        # 发布
        return self.publish_note(
            title=xhs_content["title"],
            content=xhs_content["content"],
            images=images,
            hashtags=xhs_content["hashtags"],
            topic=xhs_content["topic"]
        )
    
    def record_publish(self, article_title: str, xhs_url: str, 
                       publish_time: str = None):
        """记录发布日志"""
        if not publish_time:
            publish_time = time.strftime('%Y-%m-%d %H:%M:%S')
        
        log_entry = {
            "article_title": article_title,
            "xhs_url": xhs_url,
            "publish_time": publish_time,
            "timestamp": int(time.time())
        }
        
        # 读取现有日志
        logs = []
        if os.path.exists(self.publish_log):
            try:
                with open(self.publish_log, 'r', encoding='utf-8') as f:
                    logs = json.load(f)
            except:
                logs = []
        
        # 添加新记录
        logs.insert(0, log_entry)
        
        # 保存
        with open(self.publish_log, 'w', encoding='utf-8') as f:
            json.dump(logs[:100], f, ensure_ascii=False, indent=2)  # 保留最近100条
        
        print(f"✅ 发布记录已保存: {self.publish_log}")
    
    def get_publish_history(self, limit: int = 10) -> List[Dict]:
        """获取发布历史"""
        if not os.path.exists(self.publish_log):
            return []
        
        try:
            with open(self.publish_log, 'r', encoding='utf-8') as f:
                logs = json.load(f)
            return logs[:limit]
        except:
            return []


def main():
    """命令行入口"""
    import sys
    
    publisher = XHSPublisher()
    
    if len(sys.argv) < 2:
        print("""
小红书自动发布器

Usage:
  python xhs_publisher.py publish <article.json> <cover.jpg>
  python xhs_publisher.py history

Examples:
  # 从公众号文章发布
  python xhs_publisher.py publish output/article_0228_1450.json cover.png
  
  # 查看发布历史
  python xhs_publisher.py history
        """)
        return
    
    command = sys.argv[1]
    
    if command == "publish":
        if len(sys.argv) < 4:
            print("❌ 请提供文章JSON文件和封面图片")
            return
        
        article_file = sys.argv[2]
        cover_image = sys.argv[3]
        
        # 读取文章
        with open(article_file, 'r', encoding='utf-8') as f:
            article = json.load(f)
        
        # 发布
        result = publisher.publish_from_wechat_article(article, cover_image)
        
        if result.get("task_file"):
            print(f"\n📄 任务文件: {result['task_file']}")
    
    elif command == "history":
        history = publisher.get_publish_history()
        print(f"\n📚 最近 {len(history)} 条发布记录:\n")
        for i, record in enumerate(history, 1):
            print(f"{i}. {record['publish_time']}")
            print(f"   标题: {record['article_title'][:40]}")
            print(f"   链接: {record['xhs_url']}")
            print()
    
    else:
        print(f"未知命令: {command}")


if __name__ == "__main__":
    main()
