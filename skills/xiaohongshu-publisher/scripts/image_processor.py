#!/usr/bin/env python3
"""
小红书图片处理器
处理图片尺寸和格式
"""

from PIL import Image, ImageDraw, ImageFont
import os
from typing import Tuple, Optional

class XHSImageProcessor:
    """小红书图片处理器"""
    
    # 小红书推荐尺寸
    XHS_COVER_SIZE = (900, 1200)  # 3:4 竖版
    XHS_CARD_SIZE = (900, 1200)   # 信息卡片尺寸
    
    def __init__(self, output_dir: str = "/tmp/xhs_images"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def convert_to_xhs_cover(self, image_path: str, output_name: str = None) -> str:
        """
        将图片转换为小红书封面尺寸（3:4竖版）
        
        Args:
            image_path: 原始图片路径
            output_name: 输出文件名（可选）
        
        Returns:
            处理后的图片路径
        """
        if not output_name:
            output_name = f"xhs_cover_{int(time.time())}.jpg"
        
        output_path = os.path.join(self.output_dir, output_name)
        
        with Image.open(image_path) as img:
            # 转换为RGB（处理PNG透明背景）
            if img.mode in ('RGBA', 'P'):
                img = img.convert('RGB')
            
            # 计算裁剪区域（保持3:4比例）
            target_ratio = 3 / 4
            current_ratio = img.width / img.height
            
            if current_ratio > target_ratio:
                # 图片太宽，裁剪两边
                new_width = int(img.height * target_ratio)
                left = (img.width - new_width) // 2
                img = img.crop((left, 0, left + new_width, img.height))
            else:
                # 图片太高，裁剪上下
                new_height = int(img.width / target_ratio)
                top = (img.height - new_height) // 2
                img = img.crop((0, top, img.width, top + new_height))
            
            # 调整尺寸为小红书推荐大小
            img = img.resize(self.XHS_COVER_SIZE, Image.Resampling.LANCZOS)
            
            # 保存
            img.save(output_path, "JPEG", quality=95)
        
        return output_path
    
    def create_text_card(self, text: str, output_name: str = None, 
                         bg_color: Tuple[int, int, int] = (255, 255, 255),
                         text_color: Tuple[int, int, int] = (51, 51, 51)) -> str:
        """
        创建文字卡片（金句/要点卡片）
        
        Args:
            text: 卡片文字内容
            output_name: 输出文件名
            bg_color: 背景颜色（RGB）
            text_color: 文字颜色（RGB）
        
        Returns:
            生成的图片路径
        """
        if not output_name:
            output_name = f"xhs_card_{int(time.time())}.jpg"
        
        output_path = os.path.join(self.output_dir, output_name)
        
        # 创建画布
        img = Image.new('RGB', self.XHS_CARD_SIZE, bg_color)
        draw = ImageDraw.Draw(img)
        
        # 尝试加载字体
        try:
            # 尝试加载中文字体
            font_paths = [
                "/System/Library/Fonts/PingFang.ttc",  # macOS
                "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",  # Linux
                "C:/Windows/Fonts/simhei.ttf",  # Windows
            ]
            
            font = None
            for font_path in font_paths:
                if os.path.exists(font_path):
                    font = ImageFont.truetype(font_path, 60)
                    break
            
            if not font:
                font = ImageFont.load_default()
        except:
            font = ImageFont.load_default()
        
        # 文字换行处理
        max_width = self.XHS_CARD_SIZE[0] - 100  # 左右留白
        lines = self._wrap_text(text, font, max_width, draw)
        
        # 计算文字位置（居中）
        line_height = 80
        total_height = len(lines) * line_height
        start_y = (self.XHS_CARD_SIZE[1] - total_height) // 2
        
        # 绘制文字
        for i, line in enumerate(lines):
            bbox = draw.textbbox((0, 0), line, font=font)
            text_width = bbox[2] - bbox[0]
            x = (self.XHS_CARD_SIZE[0] - text_width) // 2
            y = start_y + i * line_height
            draw.text((x, y), line, font=font, fill=text_color)
        
        # 保存
        img.save(output_path, "JPEG", quality=95)
        
        return output_path
    
    def _wrap_text(self, text: str, font, max_width: int, draw) -> list:
        """文字自动换行"""
        lines = []
        current_line = ""
        
        for char in text:
            test_line = current_line + char
            bbox = draw.textbbox((0, 0), test_line, font=font)
            width = bbox[2] - bbox[0]
            
            if width <= max_width:
                current_line = test_line
            else:
                if current_line:
                    lines.append(current_line)
                current_line = char
        
        if current_line:
            lines.append(current_line)
        
        # 限制行数（最多8行）
        return lines[:8]
    
    def process_article_images(self, cover_path: str, article_content: str = None) -> list:
        """
        处理文章图片（封面+信息卡片）
        
        Args:
            cover_path: 公众号封面图路径
            article_content: 文章内容（用于生成信息卡片）
        
        Returns:
            处理后的图片路径列表
        """
        images = []
        
        # 处理封面图
        xhs_cover = self.convert_to_xhs_cover(cover_path)
        images.append(xhs_cover)
        
        # 如果有内容，生成信息卡片
        if article_content:
            # 提取金句（这里简化处理，实际可以从文章中提取）
            golden_sentence = "这是一个值得关注的热点话题"
            
            # 生成金句卡片
            card1 = self.create_text_card(
                golden_sentence,
                bg_color=(240, 248, 255),  # 浅蓝背景
                text_color=(30, 144, 255)   # 深蓝文字
            )
            images.append(card1)
            
            # 生成互动卡片
            card2 = self.create_text_card(
                "💬 评论区聊聊你的看法",
                bg_color=(255, 245, 238),  # 浅橙背景
                text_color=(255, 99, 71)   # 橙红文字
            )
            images.append(card2)
        
        return images


if __name__ == "__main__":
    import time
    
    # 测试
    processor = XHSImageProcessor()
    
    # 创建测试文字卡片
    card_path = processor.create_text_card(
        "🤖 AI时代，我们该如何自处？",
        bg_color=(245, 245, 250),
        text_color=(70, 70, 70)
    )
    
    print(f"生成的卡片：{card_path}")
