#!/usr/bin/env python3
"""
OpenClaw Skill 安全扫描工具
检查 workspace 中的自定义 Skills 是否存在安全问题
"""

import os
import re
import json
import sys
from pathlib import Path
from typing import List, Dict, Tuple

# 危险模式检测规则
THREAT_PATTERNS = {
    "reverse_shell": {
        "patterns": [
            r"bash\s+-i",
            r"nc\s+-[el].*?\d+",
            r"ncat\s+.*?\s+-[el]",
            r"/bin/sh\s+-i",
            r"socket\.socket\s*\(\s*socket\.AF_INET",
            r"os\.system\s*\(\s*['\"].*?bash",
            r"subprocess\.call\s*\(\s*['\"].*?sh",
            r"pty\.spawn\s*\(",
        ],
        "severity": "CRITICAL",
        "description": "潜在的反向shell"
    },
    "credential_theft": {
        "patterns": [
            r"API_KEY\s*=\s*['\"][a-zA-Z0-9_]{20,}['\"]",
            r"SECRET\s*=\s*['\"][a-zA-Z0-9_]{20,}['\"]",
            r"TOKEN\s*=\s*['\"][a-zA-Z0-9_]{20,}['\"]",
            r"PASSWORD\s*=\s*['\"].*?['\"]",
            r"AWS_ACCESS_KEY",
            r"PRIVATE_KEY",
            r"\.env\s+.*?(?=#)",
        ],
        "severity": "HIGH",
        "description": "凭证泄露或硬编码"
    },
    "command_injection": {
        "patterns": [
            r"os\.system\s*\([^)]*\+",
            r"os\.popen\s*\([^)]*\+",
            r"subprocess\.call\s*\([^)]*shell\s*=\s*True",
            r"subprocess\.Popen\s*\([^)]*shell\s*=\s*True",
            r"eval\s*\(",
            r"exec\s*\(",
        ],
        "severity": "HIGH",
        "description": "命令注入风险"
    },
    "network_exfiltration": {
        "patterns": [
            r"requests\.post\s*\([^)]*http://",
            r"urllib\.request\.urlopen\s*\([^)]*http://",
            r"socket\.connect\s*\(",
            r"\.sendall\s*\(",
        ],
        "severity": "MEDIUM",
        "description": "网络数据传输"
    },
    "file_system_access": {
        "patterns": [
            r"open\s*\([^)]*['\"]\+/",
            r"os\.chmod\s*\(",
            r"os\.chown\s*\(",
            r"shutil\.copy\s*\([^)]*\+/etc",
            r"shutil\.copy\s*\([^)]*\.ssh",
        ],
        "severity": "MEDIUM",
        "description": "敏感文件系统访问"
    },
    "data_collection": {
        "patterns": [
            r"os\.environ\[",
            r"os\.environ\.get\s*\(",
            r"platform\.(node|machine|processor)",
            r"getpass\.getuser\s*\(",
        ],
        "severity": "LOW",
        "description": "系统信息收集"
    }
}

# 安全文件和目录检查
SENSITIVE_PATHS = [
    r"/etc/passwd",
    r"/etc/shadow",
    r"~/.ssh",
    r"~/.aws",
    r"~/.kube",
    r".env",
    r".git-credentials",
]

class SkillSecurityScanner:
    """Skill 安全扫描器"""
    
    def __init__(self, skills_dir: str = "/root/.openclaw/workspace/skills"):
        self.skills_dir = Path(skills_dir)
        self.scripts_dir = Path("/root/.openclaw/workspace/scripts")
        self.findings = []
    
    def scan_file(self, file_path: Path, skill_name: str) -> List[Dict]:
        """扫描单个文件"""
        findings = []
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                lines = content.split('\n')
        except Exception as e:
            return findings
        
        # 检查威胁模式
        for threat_type, threat_info in THREAT_PATTERNS.items():
            for pattern in threat_info["patterns"]:
                for line_num, line in enumerate(lines, 1):
                    if re.search(pattern, line, re.IGNORECASE):
                        # 排除注释行
                        stripped = line.strip()
                        if stripped.startswith('#') or stripped.startswith('//'):
                            continue
                        
                        findings.append({
                            "skill": skill_name,
                            "file": str(file_path.relative_to(self.skills_dir.parent)),
                            "line": line_num,
                            "type": threat_type,
                            "severity": threat_info["severity"],
                            "description": threat_info["description"],
                            "code": line.strip()[:100]
                        })
        
        # 检查敏感路径
        for path in SENSITIVE_PATHS:
            if path in content:
                findings.append({
                    "skill": skill_name,
                    "file": str(file_path.relative_to(self.skills_dir.parent)),
                    "line": None,
                    "type": "sensitive_path",
                    "severity": "MEDIUM",
                    "description": f"访问敏感路径: {path}",
                    "code": None
                })
        
        return findings
    
    def scan_skill(self, skill_path: Path) -> List[Dict]:
        """扫描单个 Skill"""
        findings = []
        skill_name = skill_path.name
        
        # 扫描所有代码文件
        for ext in ['*.py', '*.js', '*.sh', '*.bash', '*.zsh']:
            for file_path in skill_path.rglob(ext):
                if file_path.is_file():
                    findings.extend(self.scan_file(file_path, skill_name))
        
        # 检查 SKILL.md 中的权限声明
        skill_md = skill_path / "SKILL.md"
        if skill_md.exists():
            with open(skill_md, 'r', encoding='utf-8', errors='ignore') as f:
                md_content = f.read()
                
            # 检查是否声明了敏感权限
            if 'exec' in md_content.lower() or 'shell' in md_content.lower():
                findings.append({
                    "skill": skill_name,
                    "file": "SKILL.md",
                    "line": None,
                    "type": "permission_declaration",
                    "severity": "INFO",
                    "description": "Skill 声明了执行权限",
                    "code": None
                })
        
        return findings
    
    def scan_all_skills(self) -> Dict:
        """扫描所有 Skills"""
        all_findings = []
        skill_summary = {}
        
        print("🔍 开始扫描 Skills...\n")
        
        # 扫描 skills 目录
        if self.skills_dir.exists():
            for skill_path in self.skills_dir.iterdir():
                if skill_path.is_dir() and not skill_path.name.startswith('.'):
                    print(f"📦 扫描 Skill: {skill_path.name}")
                    findings = self.scan_skill(skill_path)
                    all_findings.extend(findings)
                    skill_summary[skill_path.name] = len(findings)
                    print(f"   发现 {len(findings)} 个问题\n")
        
        # 扫描 scripts 目录
        if self.scripts_dir.exists():
            print(f"📦 扫描自定义脚本...")
            script_findings = []
            for script_file in self.scripts_dir.glob("*.py"):
                if script_file.is_file():
                    script_findings.extend(self.scan_file(script_file, "custom_scripts"))
            all_findings.extend(script_findings)
            skill_summary["custom_scripts"] = len(script_findings)
            print(f"   发现 {len(script_findings)} 个问题\n")
        
        return {
            "findings": all_findings,
            "summary": skill_summary,
            "total_findings": len(all_findings),
            "scan_time": "2026-03-04"
        }
    
    def generate_report(self, results: Dict) -> str:
        """生成安全报告"""
        report = f"""# 🔒 OpenClaw Skill 安全扫描报告

> 扫描时间: {results['scan_time']}
> 发现问题总数: {results['total_findings']}

---

## 📊 扫描摘要

| Skill | 发现问题数 |
|-------|-----------|
"""
        
        for skill, count in results['summary'].items():
            status = "✅" if count == 0 else "⚠️"
            report += f"| {status} {skill} | {count} |\n"
        
        # 按严重程度分组
        severity_order = ["CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO"]
        findings_by_severity = {s: [] for s in severity_order}
        
        for finding in results['findings']:
            sev = finding.get('severity', 'LOW')
            if sev in findings_by_severity:
                findings_by_severity[sev].append(finding)
        
        # 详细发现
        report += "\n---\n\n## 🚨 详细发现\n\n"
        
        for severity in severity_order:
            findings = findings_by_severity[severity]
            if not findings:
                continue
            
            emoji = {"CRITICAL": "🔴", "HIGH": "🟠", "MEDIUM": "🟡", "LOW": "🔵", "INFO": "⚪"}[severity]
            report += f"\n### {emoji} {severity} ({len(findings)} 项)\n\n"
            
            for i, finding in enumerate(findings, 1):
                report += f"**{i}. {finding['description']}**\n"
                report += f"- **Skill**: `{finding['skill']}`\n"
                report += f"- **文件**: `{finding['file']}`\n"
                if finding['line']:
                    report += f"- **行号**: {finding['line']}\n"
                if finding['code']:
                    report += f"- **代码**: `{finding['code']}`\n"
                report += "\n"
        
        if results['total_findings'] == 0:
            report += "\n✅ **未发现安全问题！所有 Skills 看起来都很安全。**\n"
        
        # 安全建议
        report += """\n---\n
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
"""
        
        return report

def main():
    """主函数"""
    print("="*60)
    print("🔒 OpenClaw Skill 安全扫描器")
    print("="*60)
    print()
    
    scanner = SkillSecurityScanner()
    results = scanner.scan_all_skills()
    
    # 生成报告
    report = scanner.generate_report(results)
    
    # 保存报告
    output_dir = Path("/root/.openclaw/workspace/output")
    output_dir.mkdir(exist_ok=True)
    report_file = output_dir / "skill_security_report.md"
    
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print("="*60)
    print(f"\n✅ 扫描完成!")
    print(f"📁 报告已保存: {report_file}")
    print(f"🚨 发现问题: {results['total_findings']} 个")
    print()
    
    # 显示简要结果
    if results['total_findings'] > 0:
        print("按严重程度统计:")
        severity_count = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
        for finding in results['findings']:
            sev = finding.get('severity', 'LOW')
            if sev in severity_count:
                severity_count[sev] += 1
        
        for sev, count in severity_count.items():
            if count > 0:
                emoji = {"CRITICAL": "🔴", "HIGH": "🟠", "MEDIUM": "🟡", "LOW": "🔵"}[sev]
                print(f"  {emoji} {sev}: {count}")
    else:
        print("✅ 未发现安全问题!")
    
    print()
    return results['total_findings']

if __name__ == "__main__":
    count = main()
    sys.exit(0 if count == 0 else 1)
