#!/usr/bin/env python3
"""
微信服务器验证服务
处理微信的服务器配置验证请求
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import hashlib
import json
import os

# 从配置文件读取
def get_config():
    config_path = "/root/.openclaw/workspace/projects/content-pipeline/config/automation.json"
    if os.path.exists(config_path):
        with open(config_path, 'r') as f:
            return json.load(f)
    return {}

config = get_config()
WECHAT_TOKEN = config.get('requirements', {}).get('wechat', {}).get('token', 'OpenClawAuto2026')

class WeChatHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        """处理微信验证请求"""
        from urllib.parse import urlparse, parse_qs
        
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        
        signature = params.get('signature', [''])[0]
        timestamp = params.get('timestamp', [''])[0]
        nonce = params.get('nonce', [''])[0]
        echostr = params.get('echostr', [''])[0]
        
        # 验证签名
        tmp_list = [WECHAT_TOKEN, timestamp, nonce]
        tmp_list.sort()
        tmp_str = ''.join(tmp_list)
        hashcode = hashlib.sha1(tmp_str.encode()).hexdigest()
        
        if hashcode == signature:
            self.send_response(200)
            self.end_headers()
            self.wfile.write(echostr.encode())
            print(f"✅ 微信验证成功！echostr: {echostr[:20]}...")
        else:
            self.send_response(403)
            self.end_headers()
            print(f"❌ 验证失败: signature mismatch")
    
    def log_message(self, format, *args):
        """自定义日志"""
        print(f"[{self.log_date_time_string()}] {format % args}")

def start_server(port=8080):
    print(f"🚀 启动微信验证服务器...")
    print(f"   端口: {port}")
    print(f"   Token: {WECHAT_TOKEN}")
    print(f"\n等待微信验证请求...\n")
    
    server = HTTPServer(('0.0.0.0', port), WeChatHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 服务器已停止")
        server.shutdown()

if __name__ == "__main__":
    start_server()
