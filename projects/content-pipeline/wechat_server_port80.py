#!/usr/bin/env python3
"""
微信消息推送配置服务器 - 使用 80 端口
用于微信开发者平台消息推送配置验证
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import hashlib
import time
from urllib.parse import urlparse, parse_qs

TOKEN = "OpenClawAuto2026"

class WeChatHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        """处理微信验证请求"""
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        
        signature = params.get('signature', [''])[0]
        timestamp = params.get('timestamp', [''])[0]
        nonce = params.get('nonce', [''])[0]
        echostr = params.get('echostr', [''])[0]
        
        print(f"[{time.strftime('%H:%M:%S')}] GET {self.path[:60]}...")
        
        # 验证签名
        tmp_list = [TOKEN, timestamp, nonce]
        tmp_list.sort()
        tmp_str = ''.join(tmp_list)
        expected_signature = hashlib.sha1(tmp_str.encode()).hexdigest()
        
        if expected_signature == signature:
            print(f"   ✅ 验证成功")
            self.send_response(200)
            self.send_header('Content-Type', 'text/plain')
            self.end_headers()
            self.wfile.write(echostr.encode())
        else:
            print(f"   ❌ 验证失败")
            self.send_response(403)
            self.end_headers()
    
    def do_POST(self):
        """处理微信消息推送"""
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)
        print(f"[{time.strftime('%H:%M:%S')}] POST 收到消息: {post_data[:100]}...")
        
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'success')
    
    def log_message(self, format, *args):
        pass

def start_server(port=80):
    print("=" * 60)
    print("🚀 微信消息推送配置服务器")
    print("=" * 60)
    print(f"   Token: {TOKEN}")
    print(f"   端口: {port}")
    print()
    print("请在微信开发者平台填写：")
    print(f"   URL: http://118.196.87.167/wechat")
    print(f"   Token: {TOKEN}")
    print(f"   EncodingAESKey: 随机生成")
    print(f"   消息加解密方式: 明文模式")
    print("=" * 60)
    
    server = HTTPServer(('0.0.0.0', port), WeChatHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 服务器已停止")

if __name__ == "__main__":
    start_server()
