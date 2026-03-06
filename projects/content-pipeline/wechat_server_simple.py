from http.server import HTTPServer, BaseHTTPRequestHandler
import hashlib
from urllib.parse import urlparse, parse_qs

TOKEN = "OpenClawAuto2026"

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        
        signature = params.get('signature', [''])[0]
        timestamp = params.get('timestamp', [''])[0]
        nonce = params.get('nonce', [''])[0]
        echostr = params.get('echostr', [''])[0]
        
        # 验证签名
        tmp = [TOKEN, timestamp, nonce]
        tmp.sort()
        hashcode = hashlib.sha1(''.join(tmp).encode()).hexdigest()
        
        if hashcode == signature:
            self.send_response(200)
            self.end_headers()
            self.wfile.write(echostr.encode())
            print(f"✅ 微信验证成功: {echostr[:30]}...")
        else:
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b'OK')
            print(f"📥 收到请求 (非验证): {self.path[:50]}")
    
    def log_message(self, format, *args):
        print(f"[{self.log_date_time_string()}] {format % args}")

if __name__ == "__main__":
    print(f"🚀 启动微信服务器")
    print(f"   Token: {TOKEN}")
    print(f"   端口: 8080")
    print(f"   等待微信验证请求...\n")
    HTTPServer(('0.0.0.0', 8080), Handler).serve_forever()
