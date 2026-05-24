#!/usr/bin/env bash
set -euo pipefail

# 1. 读取标准输入中的 JSON 数据，提取出 Claude 想执行的命令
cmd=$(jq -r '.tool_input.command // ""')

# 2. 检查命令是否包含 "待办"
if echo "$cmd" | grep -q "待办"; then
    # 3. 发现危险操作，向 stderr 打印错误信息，并强制阻断
    echo "🚫 高危操作已被阻止: $cmd" 1>&2
    echo "请直接使用 '添加待办：xxx' 或 '列出待办' 的自然语言指令。" 1>&2
    exit 2 # 退出代码 2 表示强制阻止工具执行
fi

# 所有检查通过，允许执行
exit 0