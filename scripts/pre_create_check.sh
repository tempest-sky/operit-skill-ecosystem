#!/bin/bash
# pre_create_check.sh - 创建新 Skill 前的预防检查脚本
# 输出：纯文本 + exit code 判断
# 用法：bash pre_create_check.sh <skill_name>

SKILL_NAME="$1"
SKILL_DIR="/sdcard/Download/Operit/skills/$SKILL_NAME"

# 颜色定义（纯文本模式，禁用 ANSI）
ERROR="[ERROR]"
SUCCESS="[SUCCESS]"
INFO="[INFO]"

# 检查参数
if [ -z "$SKILL_NAME" ]; then
    echo "$ERROR Missing skill name argument."
    echo "Usage: bash $0 <skill_name>"
    exit 1
fi

echo "$INFO Starting pre-create check for skill: $SKILL_NAME"
echo ""

# 检查 1: 重名冲突
if [ -d "$SKILL_DIR" ]; then
    echo "$ERROR Skill '$SKILL_NAME' already exists at: $SKILL_DIR"
    echo "$INFO Please choose a different name or remove the existing one."
    exit 2
fi
echo "$SUCCESS No naming conflict detected."

# 检查 2: 父目录存在性
PARENT_DIR="/sdcard/Download/Operit/skills"
if [ ! -d "$PARENT_DIR" ]; then
    echo "$ERROR Parent directory does not exist: $PARENT_DIR"
    echo "$INFO Please ensure Operit is installed and skills directory is created."
    exit 3
fi
echo "$SUCCESS Parent directory exists: $PARENT_DIR"

# 检查 3: 磁盘空间（可选）
AVAILABLE_SPACE=$(df "$PARENT_DIR" | tail -1 | awk '{print $4}')
if [ "$AVAILABLE_SPACE" -lt 1024 ]; then
    echo "$ERROR Low disk space: ${AVAILABLE_SPACE}KB available"
    echo "$INFO Please free up some space before creating new skill."
    exit 4
fi
echo "$SUCCESS Sufficient disk space: ${AVAILABLE_SPACE}KB available"

echo ""
echo "$SUCCESS Pre-create check passed for skill: $SKILL_NAME"
echo "$INFO You can now proceed to create the skill."
exit 0