#!/usr/bin/env python3
"""
微信公众号 API 发布模块
实现图文消息的自动发布功能
"""

import json
import os
import sys
import time
import requests
from datetime import datetime
from typing import Dict, List, Optional, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

class WeChatAPI:
    """微信公众号 API 封装"""
    
    BASE_URL = "https://api.weixin.qq.com/cgi-bin"
    
    def __init__(self, config_path: str = "config/automation.json"):
        self.config_path = config_path
        self.config = self._load_config()
        self.wechat_config = self.config.get('requirements', {}).get('wechat', {})
        
        self.app_id = self.wechat_config.get('app_id')
        self.app_secret = self.wechat_config.get('app_secret')
        
        # Token 缓存
        self._access_token = None
        self._token_expires = 0
        
        # 代理配置（如果需要通过代理访问微信 API）
        self.proxies = None
        # self.proxies = {'https': 'socks5://127.0.0.1:40000'}  # 如需代理可取消注释
    
    def _load_config(self) -> Dict:
        """加载配置"""
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    
    def is_configured(self) -> bool:
        """检查是否已配置微信"""
        return bool(self.app_id and self.app_secret)
    
    def get_access_token(self) -> Optional[str]:
        """
        获取微信 access_token
        文档: https://developers.weixin.qq.com/doc/offiaccount/Basic_Information/Get_access_token.html
        """
        # 检查缓存
        if self._access_token and time.time() < self._token_expires:
            return self._access_token
        
        if not self.is_configured():
            print("❌ 微信未配置: 缺少 AppID 或 AppSecret")
            return None
        
        url = f"{self.BASE_URL}/token"
        params = {
            "grant_type": "client_credential",
            "appid": self.app_id,
            "secret": self.app_secret
        }
        
        try:
            response = requests.get(url, params=params, proxies=self.proxies, timeout=30)
            data = response.json()
            
            if 'access_token' in data:
                self._access_token = data['access_token']
                # 提前 5 分钟过期，避免边界问题
                self._token_expires = time.time() + data.get('expires_in', 7200) - 300
                print(f"✅ 获取 access_token 成功 (有效期 {data.get('expires_in', 7200)} 秒)")
                return self._access_token
            else:
                error_msg = data.get('errmsg', '未知错误')
                error_code = data.get('errcode', -1)
                print(f"❌ 获取 access_token 失败: [{error_code}] {error_msg}")
                return None
                
        except Exception as e:
            print(f"❌ 请求异常: {e}")
            return None
    
    def upload_image(self, image_path: str) -> Optional[str]:
        """
        上传图片到微信素材库（永久素材）
        文档: https://developers.weixin.qq.com/doc/offiaccount/Asset_Management/Adding_Permanent_Assets.html
        
        Args:
            image_path: 本地图片路径
            
        Returns:
            media_id: 微信返回的素材 ID
        """
        access_token = self.get_access_token()
        if not access_token:
            return None
        
        url = f"{self.BASE_URL}/material/add_material"
        params = {
            "access_token": access_token,
            "type": "image"
        }
        
        try:
            if not os.path.exists(image_path):
                print(f"❌ 图片不存在: {image_path}")
                return None
            
            with open(image_path, 'rb') as f:
                files = {'media': f}
                response = requests.post(url, params=params, files=files, 
                                        proxies=self.proxies, timeout=60)
                data = response.json()
                
                if 'media_id' in data:
                    print(f"✅ 图片上传成功: {data['media_id'][:20]}...")
                    return data['media_id']
                else:
                    error_msg = data.get('errmsg', '未知错误')
                    error_code = data.get('errcode', -1)
                    print(f"❌ 图片上传失败: [{error_code}] {error_msg}")
                    return None
                    
        except Exception as e:
            print(f"❌ 上传异常: {e}")
            return None
    
    def upload_image_from_url(self, image_url: str) -> Optional[str]:
        """从 URL 下载并上传图片"""
        try:
            # 下载图片
            response = requests.get(image_url, timeout=30)
            if response.status_code != 200:
                print(f"❌ 下载图片失败: {image_url}")
                return None
            
            # 保存临时文件
            temp_path = f"/tmp/wechat_image_{int(time.time())}.jpg"
            with open(temp_path, 'wb') as f:
                f.write(response.content)
            
            # 上传
            media_id = self.upload_image(temp_path)
            
            # 清理临时文件
            if os.path.exists(temp_path):
                os.remove(temp_path)
            
            return media_id
            
        except Exception as e:
            print(f"❌ 下载/上传图片失败: {e}")
            return None
    
    def add_draft(self, title: str, content: str, thumb_media_id: str = None,
                  author: str = "", digest: str = "", content_source_url: str = "") -> Optional[Dict]:
        """
        创建图文消息草稿
        文档: https://developers.weixin.qq.com/doc/offiaccount/Draft_Box/Add_draft.html
        
        Args:
            title: 标题
            content: 图文消息的具体内容，支持 HTML 标签
            thumb_media_id: 图文消息的封面图片素材id（必须是永久素材）
            author: 作者
            digest: 图文消息的摘要，不超过120字，不填则自动抓取内容
            content_source_url: 图文消息的原文地址
            
        Returns:
            草稿信息，包含 media_id
        """
        access_token = self.get_access_token()
        if not access_token:
            return None
        
        url = f"{self.BASE_URL}/draft/add"
        params = {"access_token": access_token}
        
        # 构造文章数据
        article = {
            "title": title,
            "content": content,
            "author": author,
            "digest": digest or title[:100],
            "content_source_url": content_source_url,
            "need_open_comment": 1,  # 开启评论
            "only_fans_can_comment": 0  # 所有人可评论
        }
        
        if thumb_media_id:
            article["thumb_media_id"] = thumb_media_id
        
        payload = {
            "articles": [article]
        }
        
        try:
            # 确保中文字符正确编码，不使用 ASCII 转义
            headers = {
                'Content-Type': 'application/json; charset=utf-8'
            }
            response = requests.post(
                url, 
                params=params,
                data=json.dumps(payload, ensure_ascii=False).encode('utf-8'),
                headers=headers,
                proxies=self.proxies,
                timeout=60
            )
            data = response.json()
            
            if 'media_id' in data:
                print(f"✅ 草稿创建成功: {data['media_id'][:30]}...")
                return {
                    'media_id': data['media_id'],
                    'create_time': data.get('create_time', int(time.time()))
                }
            else:
                error_msg = data.get('errmsg', '未知错误')
                error_code = data.get('errcode', -1)
                print(f"❌ 草稿创建失败: [{error_code}] {error_msg}")
                return None
                
        except Exception as e:
            print(f"❌ 请求异常: {e}")
            return None
    
    def publish(self, media_id: str) -> Optional[Dict]:
        """
        发布草稿到公众号（群发）
        文档: https://developers.weixin.qq.com/doc/offiaccount/Publish/Publish.html
        
        Args:
            media_id: 草稿的 media_id
            
        Returns:
            发布任务信息，包含 publish_id
        """
        access_token = self.get_access_token()
        if not access_token:
            return None
        
        url = f"{self.BASE_URL}/freepublish/submit"
        params = {"access_token": access_token}
        
        payload = {
            "media_id": media_id
        }
        
        try:
            response = requests.post(
                url,
                params=params,
                json=payload,
                proxies=self.proxies,
                timeout=60
            )
            data = response.json()
            
            if data.get('errcode') == 0:
                print(f"✅ 发布任务提交成功: publish_id={data.get('publish_id')}")
                return {
                    'publish_id': data.get('publish_id'),
                    'msg_data_id': data.get('msg_data_id')
                }
            else:
                error_msg = data.get('errmsg', '未知错误')
                error_code = data.get('errcode', -1)
                print(f"❌ 发布失败: [{error_code}] {error_msg}")
                return None
                
        except Exception as e:
            print(f"❌ 请求异常: {e}")
            return None
    
    def get_publish_status(self, publish_id: str) -> Optional[Dict]:
        """
        查询发布状态
        文档: https://developers.weixin.qq.com/doc/offiaccount/Publish/Get_status.html
        """
        access_token = self.get_access_token()
        if not access_token:
            return None
        
        url = f"{self.BASE_URL}/freepublish/get"
        params = {"access_token": access_token}
        
        payload = {"publish_id": publish_id}
        
        try:
            response = requests.post(
                url,
                params=params,
                json=payload,
                proxies=self.proxies,
                timeout=30
            )
            data = response.json()
            
            # publish_status: 0-成功, 1-发布中, 2-原创审核中, 3-失败
            status_map = {
                0: "发布成功",
                1: "发布中",
                2: "原创审核中",
                3: "发布失败"
            }
            
            status = data.get('publish_status', -1)
            print(f"📊 发布状态: {status_map.get(status, f'未知状态({status})')}")
            
            return data
            
        except Exception as e:
            print(f"❌ 请求异常: {e}")
            return None
    
    def get_article_comments(self, msg_data_id: str, index: int = 0, 
                             begin: int = 0, count: int = 50) -> Optional[List[Dict]]:
        """
        获取已群发文章的评论数据
        文档: https://developers.weixin.qq.com/doc/offiaccount/Comments_Management/Get_article_comments.html
        
        Args:
            msg_data_id: 发布时返回的 msg_data_id
            index: 多图文时指定第几篇（从0开始）
            begin: 起始位置
            count: 获取数量（最大50）
            
        Returns:
            评论列表
        """
        access_token = self.get_access_token()
        if not access_token:
            return None
        
        url = f"{self.BASE_URL}/comment/list"
        params = {"access_token": access_token}
        
        payload = {
            "msg_data_id": msg_data_id,
            "index": index,
            "begin": begin,
            "count": count,
            "type": 0  # 0-普通评论+精选评论, 1-普通评论, 2-精选评论
        }
        
        try:
            response = requests.post(
                url,
                params=params,
                data=json.dumps(payload, ensure_ascii=False).encode('utf-8'),
                proxies=self.proxies,
                timeout=30
            )
            data = response.json()
            
            if data.get('errcode') == 0:
                comments = data.get('comment', [])
                total = data.get('total', 0)
                print(f"📊 获取评论成功: 共 {total} 条，本次获取 {len(comments)} 条")
                return comments
            else:
                error_msg = data.get('errmsg', '未知错误')
                print(f"❌ 获取评论失败: {error_msg}")
                return None
                
        except Exception as e:
            print(f"❌ 请求异常: {e}")
            return None
    
    def get_user_read_data(self, begin_date: str, end_date: str) -> Optional[Dict]:
        """
        获取图文阅读数据（用户分析）
        文档: https://developers.weixin.qq.com/doc/offiaccount/Analytics/Graphic_Analysis.html
        
        Args:
            begin_date: 开始日期，格式 YYYY-MM-DD
            end_date: 结束日期，格式 YYYY-MM-DD
            
        Returns:
            阅读数据统计
        """
        access_token = self.get_access_token()
        if not access_token:
            return None
        
        url = f"{self.BASE_URL}/datacube/getuserread"
        params = {"access_token": access_token}
        
        payload = {
            "begin_date": begin_date,
            "end_date": end_date
        }
        
        try:
            response = requests.post(
                url,
                params=params,
                data=json.dumps(payload, ensure_ascii=False).encode('utf-8'),
                proxies=self.proxies,
                timeout=30
            )
            data = response.json()
            
            if 'list' in data:
                return data['list']
            else:
                error_msg = data.get('errmsg', '未知错误')
                print(f"❌ 获取阅读数据失败: {error_msg}")
                return None
                
        except Exception as e:
            print(f"❌ 请求异常: {e}")
            return None
    
    def get_article_total_data(self, begin_date: str, end_date: str) -> Optional[Dict]:
        """
        获取图文群发每日数据
        文档: https://developers.weixin.qq.com/doc/offiaccount/Analytics/Graphic_Analysis.html
        
        Args:
            begin_date: 开始日期，格式 YYYY-MM-DD
            end_date: 结束日期，格式 YYYY-MM-DD
            
        Returns:
            图文统计数据
        """
        access_token = self.get_access_token()
        if not access_token:
            return None
        
        url = f"{self.BASE_URL}/datacube/getarticletotal"
        params = {"access_token": access_token}
        
        payload = {
            "begin_date": begin_date,
            "end_date": end_date
        }
        
        try:
            response = requests.post(
                url,
                params=params,
                data=json.dumps(payload, ensure_ascii=False).encode('utf-8'),
                proxies=self.proxies,
                timeout=30
            )
            data = response.json()
            
            if 'list' in data:
                return data['list']
            else:
                error_msg = data.get('errmsg', '未知错误')
                print(f"❌ 获取图文数据失败: {error_msg}")
                return None
                
        except Exception as e:
            print(f"❌ 请求异常: {e}")
            return None
    
    def delete_draft(self, media_id: str) -> bool:
        """删除草稿"""
        access_token = self.get_access_token()
        if not access_token:
            return False
        
        url = f"{self.BASE_URL}/draft/delete"
        params = {"access_token": access_token}
        
        payload = {"media_id": media_id}
        
        try:
            response = requests.post(
                url,
                params=params,
                json=payload,
                proxies=self.proxies,
                timeout=30
            )
            data = response.json()
            
            if data.get('errcode') == 0:
                print(f"✅ 草稿已删除")
                return True
            else:
                print(f"❌ 删除失败: {data.get('errmsg')}")
                return False
                
        except Exception as e:
            print(f"❌ 请求异常: {e}")
            return False
    
    def batch_get_materials(self, material_type: str = "news", offset: int = 0, 
                            count: int = 20) -> Optional[List[Dict]]:
        """
        获取素材列表
        文档: https://developers.weixin.qq.com/doc/offiaccount/Asset_Management/Get_the_total_of_all_materials.html
        """
        access_token = self.get_access_token()
        if not access_token:
            return None
        
        url = f"{self.BASE_URL}/material/batchget_material"
        params = {"access_token": access_token}
        
        payload = {
            "type": material_type,  # image, video, voice, news
            "offset": offset,
            "count": min(count, 20)  # 最大 20
        }
        
        try:
            response = requests.post(
                url,
                params=params,
                json=payload,
                proxies=self.proxies,
                timeout=30
            )
            data = response.json()
            
            if 'item' in data:
                return data['item']
            else:
                error_msg = data.get('errmsg', '未知错误')
                print(f"❌ 获取素材列表失败: {error_msg}")
                return None
                
        except Exception as e:
            print(f"❌ 请求异常: {e}")
            return None


class WeChatPublisher:
    """微信公众号发布器 - 高级封装"""
    
    def __init__(self, config_path: str = "config/automation.json"):
        self.api = WeChatAPI(config_path)
        self.history_file = "data/publish_history.json"
        os.makedirs(os.path.dirname(self.history_file), exist_ok=True)
    
    def publish_article(self, title: str, content: str, 
                        thumb_image_path: str = None,
                        author: str = "", 
                        content_source_url: str = "",
                        auto_publish: bool = True) -> Tuple[bool, str]:
        """
        发布文章到公众号
        
        Args:
            title: 文章标题
            content: 文章内容（支持 HTML）
            thumb_image_path: 封面图片路径（可选）
            author: 作者名
            content_source_url: 原文链接
            auto_publish: 是否自动发布（False 则只创建草稿）
            
        Returns:
            (success: bool, message: str)
        """
        print(f"\n{'='*60}")
        print(f"🚀 开始发布文章到公众号")
        print(f"{'='*60}")
        print(f"标题: {title[:50]}...")
        print(f"自动发布: {'是' if auto_publish else '否（仅创建草稿）'}")
        
        # 1. 上传封面图（如果有）
        thumb_media_id = None
        if thumb_image_path and os.path.exists(thumb_image_path):
            print("\n📤 步骤 1/3: 上传封面图...")
            thumb_media_id = self.api.upload_image(thumb_image_path)
            if not thumb_media_id:
                print("⚠️  封面上传失败，继续创建草稿（使用默认封面）")
        
        # 2. 创建草稿
        print("\n📝 步骤 2/3: 创建草稿...")
        digest = content[:100] if len(content) > 100 else content
        draft = self.api.add_draft(
            title=title,
            content=content,
            thumb_media_id=thumb_media_id,
            author=author,
            digest=digest,
            content_source_url=content_source_url
        )
        
        if not draft:
            return False, "创建草稿失败"
        
        # 记录历史
        self._save_history({
            'type': 'draft',
            'media_id': draft['media_id'],
            'title': title,
            'create_time': draft['create_time'],
            'timestamp': int(time.time())
        })
        
        if not auto_publish:
            print(f"\n✅ 草稿创建成功！")
            print(f"   可在公众号后台查看并手动发布")
            return True, f"草稿已创建: {draft['media_id']}"
        
        # 3. 发布
        print("\n📢 步骤 3/3: 发布文章...")
        result = self.api.publish(draft['media_id'])
        
        if result:
            self._save_history({
                'type': 'publish',
                'media_id': draft['media_id'],
                'publish_id': result.get('publish_id'),
                'msg_data_id': result.get('msg_data_id'),
                'title': title,
                'timestamp': int(time.time())
            })
            
            print(f"\n{'='*60}")
            print(f"🎉 文章发布成功！")
            print(f"{'='*60}")
            print(f"发布ID: {result.get('publish_id')}")
            print(f"消息ID: {result.get('msg_data_id')}")
            print(f"\n注意：发布需要审核，通常几分钟内完成")
            return True, f"发布成功: publish_id={result.get('publish_id')}"
        else:
            print(f"\n⚠️  草稿已创建但发布失败")
            print(f"   可手动在公众号后台发布")
            return False, "草稿已创建但发布失败"
    
    def _save_history(self, record: Dict):
        """保存发布历史"""
        history = []
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    history = json.load(f)
            except:
                history = []
        
        history.insert(0, record)
        
        # 只保留最近 100 条
        history = history[:100]
        
        with open(self.history_file, 'w', encoding='utf-8') as f:
            json.dump(history, f, ensure_ascii=False, indent=2)
    
    def get_history(self, limit: int = 10) -> List[Dict]:
        """获取发布历史"""
        if not os.path.exists(self.history_file):
            return []
        
        try:
            with open(self.history_file, 'r', encoding='utf-8') as f:
                history = json.load(f)
            return history[:limit]
        except:
            return []


def test_connection():
    """测试微信 API 连接"""
    print("🔍 测试微信公众号 API 连接...\n")
    
    api = WeChatAPI()
    
    if not api.is_configured():
        print("❌ 微信未配置")
        print("请编辑 config/automation.json 添加 AppID 和 AppSecret")
        return False
    
    print(f"AppID: {api.app_id[:10]}...")
    print(f"AppSecret: {'*' * 10}")
    print()
    
    # 测试获取 access_token
    token = api.get_access_token()
    if token:
        print(f"\n✅ API 连接测试成功！")
        print(f"Token: {token[:20]}...")
        return True
    else:
        print(f"\n❌ API 连接测试失败")
        return False


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("""
微信公众号发布模块

Usage: python wechat_api.py <command> [options]

Commands:
  test                    测试 API 连接
  publish <article.json>  发布文章（JSON 格式）
  draft <article.json>    仅创建草稿
  history                 查看发布历史
  status <publish_id>     查询发布状态
  
文章 JSON 格式示例:
{
  "title": "文章标题",
  "content": "<p>文章内容（支持 HTML）</p>",
  "author": "作者名",
  "thumb_image": "封面图路径.jpg"
}
        """)
        sys.exit(0)
    
    command = sys.argv[1]
    
    if command == "test":
        test_connection()
    
    elif command == "publish" or command == "draft":
        if len(sys.argv) < 3:
            print("❌ 请指定文章 JSON 文件路径")
            sys.exit(1)
        
        article_file = sys.argv[2]
        if not os.path.exists(article_file):
            print(f"❌ 文件不存在: {article_file}")
            sys.exit(1)
        
        with open(article_file, 'r', encoding='utf-8') as f:
            article = json.load(f)
        
        publisher = WeChatPublisher()
        success, msg = publisher.publish_article(
            title=article.get('title', '无标题'),
            content=article.get('content', ''),
            thumb_image_path=article.get('thumb_image'),
            author=article.get('author', ''),
            content_source_url=article.get('source_url', ''),
            auto_publish=(command == "publish")
        )
        
        print(f"\n结果: {msg}")
    
    elif command == "history":
        publisher = WeChatPublisher()
        history = publisher.get_history()
        print(f"\n📚 最近 {len(history)} 条发布记录:\n")
        for i, record in enumerate(history, 1):
            time_str = datetime.fromtimestamp(record['timestamp']).strftime('%m-%d %H:%M')
            print(f"{i}. [{record.get('type', 'unknown').upper()}] {time_str}")
            print(f"   标题: {record.get('title', 'N/A')[:40]}")
            if 'publish_id' in record:
                print(f"   发布ID: {record['publish_id']}")
            print()
    
    elif command == "status":
        if len(sys.argv) < 3:
            print("❌ 请指定 publish_id")
            sys.exit(1)
        
        api = WeChatAPI()
        api.get_publish_status(sys.argv[2])
    
    else:
        print(f"未知命令: {command}")
