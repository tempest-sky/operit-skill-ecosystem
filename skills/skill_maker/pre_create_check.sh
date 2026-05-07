#!/system/bin/sh
# Skill 创建前预检查脚本 v2
# 功能：清理空目录、检测同名冲突、规范化名称
# 输出：纯文本格式（无颜色代码）

SKILLS_DIR="/sdcard/Download/Operit/skills"

echo "=== Skill 创建前预检查 ==="
echo ""

# 1. 清理空目录
echo "[1/4] 清理空目录..."
empty_count=$(find "$SKILLS_DIR" -maxdepth 1 -type d -empty 2>/dev/null | wc -l)
if [ "$empty_count" -gt 0 ]; then
    find "$SKILLS_DIR" -maxdepth 1 -type d -empty -delete
    echo "[清理] 已删除 $empty_count 个空目录"
else
    echo "[OK] 无空目录"
fi
echo ""

# 2. 检测含特殊字符的目录名
echo "[2/4] 检测特殊字符目录..."
special_count=0
for dir in "$SKILLS_DIR"/*/; do
    name=$(basename "$dir")
    # 检查是否只包含小写字母、数字、下划线
    if ! echo "$name" | grep -qE '^[a-z0-9_]+$'; then
        echo "[警告] 发现特殊字符目录：'$name'"
        special_count=$((special_count + 1))
    fi
done
if [ "$special_count" -eq 0 ]; then
    echo "[OK] 无特殊字符目录"
fi
echo ""

# 3. 检测重复目录（同名但 inode 不同）
echo "[3/4] 检测重复目录..."
duplicate_found=0
for base_name in $(ls "$SKILLS_DIR" 2>/dev/null | sort | uniq -d); do
    echo "[错误] 发现重复目录名：'$base_name'"
    # 列出所有变体
    ls -d "$SKILLS_DIR/$base_name"* 2>/dev/null | while read dup_dir; do
        inode=$(stat "$dup_dir" | grep "Inode:" | awk '{print $2}')
        file_count=$(ls -la "$dup_dir" 2>/dev/null | wc -l)
        echo "       -> $dup_dir (Inode: $inode, 文件数：$((file_count - 3)))"
    done
    duplicate_found=1
done
if [ "$duplicate_found" -eq 0 ]; then
    echo "[OK] 无重复目录"
fi
echo ""

# 4. 显示当前 skill 列表
echo "[4/4] 当前有效 skill 列表:"
ls -d "$SKILLS_DIR"/*/ 2>/dev/null | while read dir; do
    name=$(basename "$dir")
    file_count=$(ls -la "$dir" 2>/dev/null | grep -c "^-")
    echo "       - $name ($file_count 个文件)"
done
echo ""

# 总结
echo "=== 检查完成 ==="
total_skills=$(ls -d "$SKILLS_DIR"/*/ 2>/dev/null | wc -l)
echo "有效 skill 数量：$total_skills"

if [ "$empty_count" -gt 0 ] || [ "$special_count" -gt 0 ] || [ "$duplicate_found" -gt 0 ]; then
    echo "[建议] 创建新 skill 前先运行此脚本清理环境"
    exit 1
else
    echo "[OK] 环境干净，可以安全创建新 skill"
    exit 0
fi
