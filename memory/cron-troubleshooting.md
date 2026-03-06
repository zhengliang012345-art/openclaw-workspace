# Cron定时任务问题排查指南

> 记录配置过程中常见问题及解决方案

---

## 问题1：任务没有按时触发

**现象**：设置了14:10的任务，但到点没有执行

**排查步骤**：
1. 检查cron是否启用：`openclaw cron status`
2. 检查Gateway是否在运行：`openclaw gateway status`
3. 检查时区设置是否正确（默认UTC，需加`--tz "Asia/Shanghai"`）
4. 检查系统时间是否正确：`date`

**解决方案**：
```bash
# 确认cron已启用
openclaw config get | grep cron.enabled  # 应为true

# 重启Gateway确保cron服务正常
openclaw gateway restart

# 使用时区参数
openclaw cron add ... --tz "Asia/Shanghai"
```

---

## 问题2：systemEvent vs agentTurn 混淆

**现象**：任务创建成功但执行时报错，或没有预期行为

**原因**：`sessionTarget`和`payload.kind`不匹配

**规则**：
| sessionTarget | payload.kind | 用途 |
|--------------|--------------|------|
| main | systemEvent | 触发heartbeat，在主会话执行 |
| isolated | agentTurn | 独立会话执行，可指定model |

**常见错误**：
- ❌ `sessionTarget: "main"` + `payload.kind: "agentTurn"` → 会报错
- ❌ `sessionTarget: "isolated"` + `payload.kind: "systemEvent"` → 会报错

**正确示例**：
```json
// Main session + systemEvent
{
  "sessionTarget": "main",
  "payload": {
    "kind": "systemEvent",
    "text": "检查邮件"
  }
}

// Isolated session + agentTurn
{
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "分析数据"
  }
}
```

---

## 问题3：Heartbeat任务没有响应

**现象**：systemEvent发送了，但agent没有执行相应操作

**原因**：
1. HEARTBEAT.md不存在或内容不正确
2. Agent回复了`HEARTBEAT_OK`（表示无需处理）
3. 提示词不够明确

**解决方案**：
1. 确保HEARTBEAT.md存在且有明确指令
2. 检查systemEvent的text是否包含足够上下文
3. 查看heartbeat的执行日志

**推荐systemEvent格式**：
```
Read HEARTBEAT.md if it exists (workspace context). 
Follow it strictly. 
Do not infer or repeat old tasks from prior chats. 
If nothing needs attention, reply HEARTBEAT_OK.
```

---

## 问题4：Isolated任务输出没有送达

**现象**：任务执行了，但没有收到消息

**排查**：
1. 是否加了`--deliver`或`deliver: true`？
2. channel和target是否正确？
3. 查看任务运行历史：`openclaw cron runs <jobId>`

**注意**：isolated任务默认会post summary到main session，但不会deliver到channel除非显式指定。

---

## 问题5：时区问题

**现象**：任务在错误的时间执行（如比预期早8小时）

**原因**：未指定时区，默认使用UTC

**解决方案**：
```bash
# CLI方式
openclaw cron add ... --tz "Asia/Shanghai"

# JSON配置
{
  "schedule": {
    "kind": "cron",
    "expr": "10 14 * * *",
    "tz": "Asia/Shanghai"
  }
}
```

---

## 问题6：重复执行或遗漏

**现象**：
- 同一个任务执行了多次
- 某些天没有执行

**排查**：
1. 检查是否创建了重复的任务：`openclaw cron list`
2. 检查Gateway是否重启过（重启后会重新加载任务）
3. 查看运行历史是否有失败记录

---

## 问题7：环境变量/路径问题

**现象**：isolated session中执行命令时找不到文件或权限不足

**原因**：isolated session是干净环境，没有继承主会话的环境变量和工作目录

**解决方案**：
- 在message中使用绝对路径
- 显式设置环境变量
- 或使用main session执行

---

## 调试技巧

### 1. 手动触发测试
```bash
openclaw cron run <jobId> --force
```

### 2. 查看运行日志
```bash
openclaw cron runs <jobId> --limit 10
```

### 3. 检查job配置
```bash
openclaw cron list
# 查看具体配置细节
```

### 4. 查看Gateway日志
```bash
tail -f ~/.openclaw/logs/gateway.log | grep cron
```

---

## 推荐的验证流程

创建新任务后：

1. ✅ `openclaw cron list` 确认任务存在
2. ✅ 检查schedule、sessionTarget、payload配置
3. ✅ `openclaw cron run <jobId> --force` 手动测试
4. ✅ 确认输出符合预期
5. ✅ 等待下次自动执行，验证定时触发

---

## 当前AI新闻任务的配置

```json
{
  "name": "每日AI新闻整理",
  "schedule": {
    "kind": "cron",
    "expr": "10 14 * * *",
    "tz": "Asia/Shanghai"
  },
  "sessionTarget": "main",
  "payload": {
    "kind": "systemEvent",
    "text": "Read HEARTBEAT.md if it exists (workspace context). Follow it strictly. Do not infer or repeat old tasks from prior chats. If nothing needs attention, reply HEARTBEAT_OK."
  },
  "enabled": true
}
```

---

*最后更新：2026-02-26*
