# tools.py
import json
import os
import datetime
import smtplib
import subprocess

TODO_FILE = "todos.json"

def get_current_time() -> str:
    """获取当前时间"""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def add_todo(task: str) -> str:
    """添加待办事项"""
    todos = []
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, 'r') as f:
            todos = json.load(f)
    todos.append({"task": task, "created": get_current_time()})
    with open(TODO_FILE, 'w') as f:
        json.dump(todos, f, indent=2)
    return f"已添加：{task}"

def list_todos() -> str:
    """列出所有待办"""
    if not os.path.exists(TODO_FILE):
        return "暂无待办"
    with open(TODO_FILE, 'r') as f:
        todos = json.load(f)
    if not todos:
        return "暂无待办"
    return "\n".join([f"- {t['task']} (创建于 {t['created']})" for t in todos])

def send_email_reminder(email: str) -> str:
    """发送邮件提醒（示例，需配置SMTP）"""
    # 此处仅为示意，真正使用需要配置邮箱账号和密码
    print(f"模拟发送邮件至 {email}，内容：{list_todos()}")
    return f"提醒邮件已发送至 {email}"

def execute_command(cmd: str) -> str:
    """执行shell命令（需二次确认）"""
    # 注意：实际调用前应在 Claude Code 外手动确认
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout if result.returncode == 0 else result.stderr
