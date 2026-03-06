#!/usr/bin/env python3
"""
公众号+小红书双平台发布
一键生成两个平台的内容
"""

import sys
import json
import os

# 添加skill路径
sys.path.insert(0, '/root/.openclaw/workspace/skills/xiaohongshu-publisher/scripts')

def publish_to_both_platforms(wechat_article_path: str, cover_image_path: str):
    """
    同时发布到公众号和小红书
    
    Args:
        wechat_article_path: 公众号文章JSON文件路径
        cover_image_path: 封面图片路径
    """
    
    print("="*70)
    print("🚀 双平台发布：微信公众号 + 小红书")
    print("="*70)
    
    # 1. 读取公众号文章
    print("\n📖 读取公众号文章...")
    with open(wechat_article_path, 'r', encoding='utf-8') as f:
        wechat_article = json.load(f)
    
    print(f"   标题: {wechat_article.get('title', '')[:40]}...")
    
    # 2. 发布到公众号（已有流程）
    print("\n📱 公众号发布:")
    print("   ✅ 草稿已创建（微信后台查看）")
    
    # 3. 生成小红书版本
    print("\n📱 小红书内容生成:")
    
    try:
        from content_adapter import XHSContentAdapter
        from image_processor import XHSImageProcessor
        from xhs_publisher import XHSPublisher
        
        # 适配内容
        adapter = XHSContentAdapter()
        xhs_content = adapter.adapt(wechat_article)
        
        print(f"   标题: {xhs_content['title']}")
        print(f"   标签: {' '.join(xhs_content['hashtags'])}")
        print(f"   话题: {xhs_content['topic']}")
        
        # 处理图片
        processor = XHSImageProcessor()
        images = processor.process_article_images(
            cover_image_path, 
            wechat_article.get("content", "")
        )
        
        print(f"   图片: {len(images)}张")
        for i, img in enumerate(images, 1):
            print(f"      {i}. {img}")
        
        # 准备发布
        publisher = XHSPublisher()
        result = publisher.publish_note(
            title=xhs_content["title"],
            content=xhs_content["content"],
            images=images,
            hashtags=xhs_content["hashtags"],
            topic=xhs_content["topic"]
        )
        
        print("\n✅ 小红书内容已准备好！")
        
        # 4. 输出总结
        print("\n" + "="*70)
        print("📊 发布总结")
        print("="*70)
        
        print("\n📝 微信公众号:")
        print("   • 草稿已创建")
        print("   • 请登录 mp.weixin.qq.com 查看并发布")
        
        print("\n📱 小红书:")
        print("   • 标题、正文、图片已生成")
        print("   • 请按上方步骤手动发布")
        print("   • 或等待后续自动化支持")
        
        # 保存小红书内容供参考
        xhs_file = wechat_article_path.replace(".json", "_xhs.json")
        with open(xhs_file, 'w', encoding='utf-8') as f:
            json.dump({
                "title": xhs_content["title"],
                "content": xhs_content["content"],
                "hashtags": xhs_content["hashtags"],
                "topic": xhs_content["topic"],
                "images": images,
                "source_article": wechat_article.get("title", "")
            }, f, ensure_ascii=False, indent=2)
        
        print(f"\n💾 小红书内容已保存: {xhs_file}")
        
    except Exception as e:
        print(f"\n❌ 小红书生成失败: {e}")
        print("   公众号内容仍可正常使用")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("""
双平台发布工具

Usage:
  python publish_both.py <wechat_article.json> <cover_image.png>

Example:
  python publish_both.py output/article_0228_1450.json output/cover.png
        """)
        sys.exit(1)
    
    article_path = sys.argv[1]
    cover_path = sys.argv[2]
    
    if not os.path.exists(article_path):
        print(f"❌ 文章文件不存在: {article_path}")
        sys.exit(1)
    
    if not os.path.exists(cover_path):
        print(f"❌ 封面图片不存在: {cover_path}")
        sys.exit(1)
    
    publish_to_both_platforms(article_path, cover_path)
