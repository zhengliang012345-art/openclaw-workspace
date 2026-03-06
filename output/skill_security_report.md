# 🔒 OpenClaw Skill 安全扫描报告

> 扫描时间: 2026-03-04
> 发现问题总数: 17

---

## 📊 扫描摘要

| Skill | 发现问题数 |
|-------|-----------|
| ✅ github | 0 |
| ✅ wechat-article-optimizer | 0 |
| ✅ veadk-go-skills | 0 |
| ✅ video-generate | 0 |
| ✅ agent-browser | 0 |
| ✅ veadk-skills | 0 |
| ✅ moltbook | 0 |
| ✅ image-generate | 0 |
| ✅ bytedance-agentkit | 0 |
| ✅ xiaohongshu-publisher | 0 |
| ⚠️ custom_scripts | 17 |

---

## 🚨 详细发现


### 🟠 HIGH (6 项)

**1. 凭证泄露或硬编码**
- **Skill**: `custom_scripts`
- **文件**: `scripts/skill_security_scanner.py`
- **行号**: 36
- **代码**: `r"AWS_ACCESS_KEY",`

**2. 凭证泄露或硬编码**
- **Skill**: `custom_scripts`
- **文件**: `scripts/skill_security_scanner.py`
- **行号**: 37
- **代码**: `r"PRIVATE_KEY",`

**3. 命令注入风险**
- **Skill**: `custom_scripts`
- **文件**: `scripts/skill_security_scanner.py`
- **行号**: 285
- **代码**: `- 避免: `os.system('ls ' + user_input)` ❌`

**4. 命令注入风险**
- **Skill**: `custom_scripts`
- **文件**: `scripts/skill_security_scanner.py`
- **行号**: 277
- **代码**: `1. **避免使用 `eval()` 和 `exec()`**`

**5. 命令注入风险**
- **Skill**: `custom_scripts`
- **文件**: `scripts/skill_security_scanner.py`
- **行号**: 278
- **代码**: `- 使用 `ast.literal_eval()` 替代`

**6. 命令注入风险**
- **Skill**: `custom_scripts`
- **文件**: `scripts/skill_security_scanner.py`
- **行号**: 277
- **代码**: `1. **避免使用 `eval()` 和 `exec()`**`


### 🟡 MEDIUM (8 项)

**1. 访问敏感路径: /etc/passwd**
- **Skill**: `custom_scripts`
- **文件**: `scripts/skill_security_scanner.py`

**2. 访问敏感路径: /etc/shadow**
- **Skill**: `custom_scripts`
- **文件**: `scripts/skill_security_scanner.py`

**3. 访问敏感路径: ~/.ssh**
- **Skill**: `custom_scripts`
- **文件**: `scripts/skill_security_scanner.py`

**4. 访问敏感路径: ~/.aws**
- **Skill**: `custom_scripts`
- **文件**: `scripts/skill_security_scanner.py`

**5. 访问敏感路径: ~/.kube**
- **Skill**: `custom_scripts`
- **文件**: `scripts/skill_security_scanner.py`

**6. 访问敏感路径: .env**
- **Skill**: `custom_scripts`
- **文件**: `scripts/skill_security_scanner.py`

**7. 访问敏感路径: .git-credentials**
- **Skill**: `custom_scripts`
- **文件**: `scripts/skill_security_scanner.py`

**8. 访问敏感路径: .env**
- **Skill**: `custom_scripts`
- **文件**: `scripts/tavily_search.py`


### 🔵 LOW (3 项)

**1. 系统信息收集**
- **Skill**: `custom_scripts`
- **文件**: `scripts/skill_security_scanner.py`
- **行号**: 288
- **代码**: `- 使用环境变量: `os.environ.get('API_KEY')``

**2. 系统信息收集**
- **Skill**: `custom_scripts`
- **文件**: `scripts/tavily_search.py`
- **行号**: 38
- **代码**: `api_key = os.environ.get("TAVILY_API_KEY")`

**3. 系统信息收集**
- **Skill**: `custom_scripts`
- **文件**: `scripts/tavily_search.py`
- **行号**: 62
- **代码**: `} if os.environ.get("USE_WARP_PROXY") == "1" else None`


---

## 💡 安全建议

### 对于 Skill 开发者

1. **避免使用 `eval()` 和 `exec()`**
   - 使用 `ast.literal_eval()` 替代
   - 如需动态执行，使用沙箱环境

2. **谨慎使用 shell 命令**
   - 优先使用 Python 标准库
   - 必须使用时，使用参数列表而非字符串拼接
   - 示例: `subprocess.run(['ls', '-la'], check=True)` ✅
   - 避免: `os.system('ls ' + user_input)` ❌

3. **不要硬编码凭证**
   - 使用环境变量: `os.environ.get('API_KEY')`
   - 使用配置文件（.gitignore 排除）
   - 使用密钥管理服务

4. **限制网络访问**
   - 明确声明需要访问的域名
   - 使用 HTTPS 而非 HTTP
   - 验证 SSL 证书

5. **文件系统安全**
   - 避免访问用户 home 目录外的敏感文件
   - 不要修改系统文件
   - 使用临时目录处理文件

### 对于 Skill 用户

1. **审查 Skill 权限**
   - 阅读 SKILL.md 了解所需权限
   - 警惕需要 "shell" 或 "network" 权限的 Skill

2. **检查代码**
   - 快速查看 scripts/ 目录下的代码
   - 寻找可疑的网络请求或文件操作

3. **隔离运行**
   - 使用 Docker 容器运行 OpenClaw
   - 限制文件系统访问权限

4. **保持更新**
   - 及时更新 Skills 到最新版本
   - 关注安全公告

---

*报告生成时间: 2026-03-04*
*扫描工具: Custom Skill Security Scanner*
