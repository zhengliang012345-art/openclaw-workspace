#!/usr/bin/env python3
"""
微信消息推送配置诊断工具
用于排查微信开发者平台消息推送验证失败问题
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import hashlib
import time
from urllib.parse import urlparse, parse_qs

TOKEN = "OpenClawAuto2026"

class DiagnosticHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        """处理所有 GET 请求，详细记录调试信息"""
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        
        # 提取参数
        signature = params.get('signature', [''])[0]
        timestamp = params.get('timestamp', [''])[0]
        nonce = params.get('nonce', [''])[0]
        echostr = params.get('echostr', [''])[0]
        
        # 打印详细调试信息
        print("=" * 60)
        print(f"📥 收到验证请求 [{time.strftime('%H:%M:%S')}]")
        print(f"   完整路径: {self.path}")
        print(f"   参数解析:")
        print(f"     signature: {signature}")
        print(f"     timestamp: {timestamp}")
        print(f"     nonce:     {nonce}")
        print(f"     echostr:   {echostr[:50] if echostr else '(empty)'}...")
        
        # 计算签名
        tmp_list = [TOKEN, timestamp, nonce]
        tmp_list.sort()
        tmp_str = ''.join(tmp_list)
        expected_signature = hashlib.sha1(tmp_str.encode()).hexdigest()
        
        print(f"\n   签名验证:")
        print(f"     参与排序的字符串: {tmp_list}")
        print(f"     拼接后的字符串: {tmp_str}")
        print(f"     计算的 signature: {expected_signature}")
        print(f"     收到的 signature: {signature}")
        print(f"     是否匹配: {expected_signature == signature}")
        
        # 返回响应
        if expected_signature == signature:
            print(f"\n✅ 验证成功！返回 echostr")
            self.send_response(200)
            self.send_header('Content-Type', 'text/plain')
            self.end_headers()
            self.wfile.write(echostr.encode())
        else:
            print(f"\n❌ 验证失败！返回 403")
            self.send_response(403)
            self.send_header('Content-Type', 'text/plain')
            self.end_headers()
            self.wfile.write(b'signature invalid')
        
        print("=" * 60 + "\n")
    
    def log_message(self, format, *args):
        pass  # 禁用默认日志

def start_server(port=8080):
    print("=" * 60)
    print("🚀 微信消息推送配置诊断服务器")
    print("=" * 60)
    print(f"   Token: {TOKEN}")
    print(f"   端口: {port}")
    print(f"   URL示例: http://你的IP:{port}/wechat")
    print()
    print("请在微信开发者平台填写以下信息：")
    print(f"   URL: http://你的服务器IP:{port}/wechat")
    print(f"   Token: {TOKEN}")
    print(f"   EncodingAESKey: (随机生成即可)")
    print(f"   消息加解密方式: 明文模式")
    print()
    print("等待微信验证请求...")
    print("=" * 60 + "\n")
    
    server = HTTPServer(('0.0.0.0', port), DiagnosticHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 服务器已停止")

if __name__ == "__main__":
    import sys
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8888
    start_server(port)
