# harness_study

Claude Code Harness 机制研究项目。

## 研究目标

深入理解 Claude Code 的 harness 运行机制，包括：
- **Hooks** — pre/post tool call 钩子、事件触发机制
- **Skills** — 自定义 slash command 的结构与编写方式
- **Settings** — settings.json / settings.local.json 权限与配置体系
- **Memory** — 跨会话记忆系统（文件结构、读写时机）
- **MCP** — Model Context Protocol 服务接入与工具扩展
- **Agents** — subagent 类型、任务委托、并发模型

## 项目结构（规划中）

```
harness_study/
├── hooks/          # hook 实验脚本
├── skills/         # 自定义 skill 示例
├── mcp/            # MCP server 示例
├── notes/          # 研究笔记（Markdown）
└── experiments/    # 独立实验目录
```

## 开发环境

- Claude Code CLI（当前会话模型：claude-opus-4-7）
- Shell: zsh / macOS Darwin 24.6.0

## 常用命令

```bash
# 查看当前 settings
cat ~/.claude/settings.json

# 查看已注册 hooks
cat .claude/settings.json 2>/dev/null || echo "no project settings"

# 列出已有 skills
ls ~/.claude/skills/ 2>/dev/null
```

## 研究参考

- Claude Code 官方文档：https://docs.anthropic.com/claude-code
- 项目灵感：garrytan/gstack（待访问）

## 约定

- 实验脚本放 `experiments/` 下，每个实验一个子目录
- 笔记用 Markdown，文件名格式 `YYYY-MM-DD-topic.md`
- 有价值的发现及时提交，commit message 用中文
