# Cron定时任务配置速查

> 基于官方文档的简化流程记录

## 三种场景

| 场景 | 命令模板 |
|------|---------|
| **一次性提醒** | `openclaw cron add --name "提醒名" --at "20m" --session main --system-event "提醒内容" --wake now --delete-after-run` |
| **定时执行** | `openclaw cron add --name "任务名" --cron "0 14 * * *" --tz "Asia/Shanghai" --session isolated --message "任务提示" --deliver` |
| **间隔执行** | `openclaw cron add --name "任务名" --every "30m" --session main --system-event "检查..."` |

## 关键参数

- `--session main` → 在主会话执行（共享上下文）
- `--session isolated` → 独立会话执行（干净环境，可指定model）
- `--system-event` → main session专用，触发heartbeat
- `--message` → isolated session专用，agent执行的prompt
- `--deliver` → 将结果发送到channel
- `--wake now` → 立即唤醒执行

## AI新闻任务示例

```bash
openclaw cron add \
  --name "每日AI新闻" \
  --cron "10 14 * * *" \
  --tz "Asia/Shanghai" \
  --session main \
  --system-event "Read HEARTBEAT.md if it exists (workspace context). Follow it strictly. Do not infer or repeat old tasks from prior chats. If nothing needs attention, reply HEARTBEAT_OK." \
  --wake now
```

## 管理命令

```bash
openclaw cron list          # 查看所有任务
openclaw cron run <jobId>   # 手动执行
openclaw cron remove <jobId> # 删除任务
openclaw cron runs <jobId>  # 查看执行历史
```

## 存储位置

- 任务配置：`~/.openclaw/cron/jobs.json`
- 执行历史：`~/.openclaw/cron/runs/<jobId>.jsonl`

## Heartbeat vs Cron 选择

- **Heartbeat** → 批量检查、可以漂移、上下文共享
- **Cron** → 精确时间、独立执行、一次性提醒

---
参考：/usr/lib/node_modules/openclaw/docs/automation/cron-jobs.md
