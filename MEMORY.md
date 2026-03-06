# 待处理问题清单

## 🔴 高优先级

### 1. 服务器网络代理问题
**状态**: 待处理  
**创建时间**: 2025-02-27  
**问题描述**:
- 服务器无法直接访问 Google、GitHub 等海外网站
- 已安装 Cloudflare WARP，但 HTTPS 连接不稳定
- GitHub 无法访问，影响 `git clone` 和 `npm install`

**已尝试方案**:
- ✅ 安装 Cloudflare WARP SOCKS5 代理 (127.0.0.1:40000)
- ✅ 配置系统环境变量 http_proxy/https_proxy
- ✅ 配置 git 代理
- ❌ WARP 免费版对 GitHub 连接不稳定

**待尝试方案**:
1. 升级到 WARP+ ($4.99/月)
2. 购买 JustMySocks 代理 ($5.88/月)
3. 切换到 WireGuard 全局模式
4. 自建海外 VPS 代理

**影响**:
- `web_search` 工具 (Brave API) 无法使用
- `web_fetch` 工具无法抓取海外网站
- `agent-browser` 访问海外网站不稳定
- `git clone` GitHub 仓库缓慢或失败

**临时解决方案**:
- 使用 `curl -x socks5://127.0.0.1:40000` 访问 Google
- 对于 GitHub，可以暂时使用国内镜像 (gitee.com)

**检查结果参考** (2025-02-27):
```
| 网站 | 状态 | 延迟 | 说明 |
|------|------|------|------|
| Google (HTTP) | ✅ 302 | 0.9s | 正常 |
| Google (HTTPS+TLS1.3) | ✅ 302 | 1.2s | 正常 |
| Cloudflare | ✅ 200 | 2.2s | 正常 |
| Google (HTTPS默认) | ❌ 超时 | 5s+ | 不稳定 |
| GitHub | ❌ 无法访问 | - | 连接失败 |
| 百度(国内) | ✅ 200 | 0.1s | 正常 |
```

---

## 🟡 中优先级

### 2. 字节跳动 Skills 缺少依赖
**状态**: 待处理  
**创建时间**: 2025-02-27  
**问题描述**:
- 已安装字节跳动 agentkit-samples 的 skills（web-search, link-reader 等）
- 运行 skills 时缺少 Python 依赖包

**缺少的依赖包**:
- `veadk` - 字节内部 SDK，公网 PyPI 无法安装
- `volcenginesdkarkruntime` - 火山引擎 SDK

**错误信息**:
```
ModuleNotFoundError: No module named 'veadk'
```

**待尝试方案**:
1. 配置字节跳动内部 PyPI 源（需要内网/VPN环境）
2. 安装火山引擎官方 Python SDK: `pip install volcengine-python-sdk`
3. 联系字节同事获取 veadk 包或使用替代方案

**影响**:
- web-search skill 无法使用
- link-reader skill 无法使用
- 其他火山引擎相关 skills 无法使用

**临时解决方案**:
- 直接使用火山引擎 API（不通过 skills）
- 等待进入字节内网环境后再配置

---

## 🟢 低优先级

（暂无）
