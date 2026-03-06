#!/usr/bin/env python3
"""
内容创作流水线 v3.0 - 全自动发布系统配置检查
快速检查当前配置状态
"""

import json
import os

def check_config():
    config_file = "config/automation.json"
    
    print("=" * 60)
    print("🚀 内容创作流水线 - 全自动版 (v3.0)")
    print("=" * 60)
    print()
    
    if not os.path.exists(config_file):
        print("❌ 配置文件不存在")
        print("   请先运行配置向导")
        return
    
    with open(config_file, 'r') as f:
        config = json.load(f)
    
    wechat = config.get('requirements', {}).get('wechat', {})
    server = config.get('requirements', {}).get('server', {})
    
    steps = []
    
    # Step 1: 微信配置
    if wechat.get('app_id') and wechat.get('app_secret'):
        steps.append(("✅", "微信公众号开发者权限", "已配置"))
    else:
        steps.append(("⏳", "微信公众号开发者权限", "待配置"))
        print("步骤 1: 申请微信公众号开发者权限")
        print("   • 登录 https://mp.weixin.qq.com/")
        print("   • 进入「开发」→「基本配置」")
        print("   • 启用开发者模式")
        print("   • 获取 AppID 和 AppSecret")
        print()
    
    # Step 2: 服务器域名
    if server.get('domain'):
        steps.append(("✅", "服务器域名配置", "已配置"))
    else:
        steps.append(("⏳", "服务器域名配置", "待配置"))
        print("步骤 2: 配置服务器域名")
        print("   • 准备已备案的域名")
        print("   • 配置 HTTPS SSL 证书")
        print("   • 将域名指向本服务器 IP")
        print()
    
    # Step 3: IP 白名单
    steps.append(("⏳", "微信 IP 白名单", "待配置"))
    print("步骤 3: 配置微信 IP 白名单")
    print("   • 获取服务器公网 IP")
    print("   • 在微信后台添加 IP 白名单")
    print()
    
    # Step 4: 消息服务器
    steps.append(("⏳", "消息服务器配置", "待配置"))
    print("步骤 4: 配置消息服务器")
    print("   • 设置服务器 URL")
    print("   • 配置 Token 验证")
    print("   • 设置消息加解密密钥")
    print()
    
    print("=" * 60)
    
    pending = sum(1 for s in steps if s[0] == "⏳")
    if pending == 0:
        print("🎉 所有配置完成！可以运行全自动流程了。")
    else:
        print(f"⚠️  还有 {pending} 项配置待完成")
    
    print("=" * 60)

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    check_config()
