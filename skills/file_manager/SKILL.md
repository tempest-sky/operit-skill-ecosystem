---
name: file_manager
description: 文件管理技能，支持浏览、移动、复制、删除、重命名等基础文件操作
---

## 适用场景

- 文件浏览与目录结构查看
- 文件移动/复制/删除/重命名
- 批量文件操作
- 文件信息获取（大小、修改时间、权限）
- 文件搜索与过滤

## 执行步骤

### 1. 浏览目录
```
list_files: path="/sdcard/Download"
```

### 2. 读取文件
```
read_file: path="/sdcard/Download/example.txt"
```

### 3. 移动文件
```
shell: command="mv /sdcard/Download/src.txt /sdcard/Download/dest.txt"
```

### 4. 复制文件
```
shell: command="cp /sdcard/Download/src.txt /sdcard/Download/dest.txt"
```

### 5. 删除文件
```
delete_file: path="/sdcard/Download/unwanted.txt"
```

### 6. 批量操作
```
find_files: path="/sdcard/Download", pattern="*.log"
```

### 7. 文件搜索
```
grep_code: path="/sdcard/Download", pattern="关键词", file_pattern="*.txt"
```

## 约束边界

- 不修改系统目录（/system、/vendor 等）
- 不删除用户未明确确认的文件
- 批量操作前需列出受影响文件清单
- 大文件（>100MB）操作前需提示
- 不支持直接编辑二进制文件

## 期望输出

- 操作结果确认（成功/失败）
- 受影响文件清单
- 错误信息（如有）
- 操作耗时（可选）

## 可用工具

- list_files
- read_file
- read_file_part
- apply_file
- delete_file
- make_directory
- find_files
- grep_code
- grep_context
- super_admin:shell
- super_admin:terminal

## 最佳实践

### 路径处理规范
| 场景 | 推荐做法 | 注意事项 |
|------|----------|----------|
| 特殊字符路径 | 使用引号包裹或用 find 替代 ls | 换行符/空格会导致 ls 输出解析错误 |
| 深层目录访问 | 先用 cd 进入目录再操作 | 避免路径字符串过长导致截断 |
| 路径验证 | 操作前用 stat 确认目标存在 | 防止误操作不存在的文件 |

### 命令执行优化
- 使用 `find` 替代 `ls` 进行目录遍历（对特殊字符更鲁棒）
- 显式设置 `timeoutMs` 避免命令卡死（推荐 15000ms）
- 批量删除用 `find -delete` 而非循环调用 delete_file
- 检查空文件夹用 `find -empty` 而非手动遍历

### 文件系统兼容性
| 现象 | 可能原因 | 解决方案 |
|------|----------|----------|
| 文件管理器显示重复文件夹 | 名称含特殊字符（换行/空格） | 用 find+stat 检查 inode 区分 |
| 删除后仍显示文件 | Android 媒体存储缓存延迟 | 等待扫描完成或重启文件管理器 |
| shell 命令返回异常 | 会话状态中断或超时 | 重试命令或显式设置超时 |

## 故障排查

### 常见问题 Q&A

**Q: 为什么 ls 命令无法列出某些文件夹？**
A: 路径含特殊字符时 ls 输出会换行导致解析错误。改用 `find <path> -maxdepth 1` 更可靠。

**Q: 为什么文件管理器显示两个同名文件夹？**
A: 其中一个名称可能含不可见字符（如换行符）。用 `stat` 检查 inode 区分，删除空的那个。

**Q: 为什么删除命令执行成功但文件仍可见？**
A: Android 媒体存储层有缓存延迟。等待 30 秒或触发媒体扫描刷新。

**Q: apply_file 工具报错 type 参数错误？**
A: replace 模式必须同时提供 path、old、new 三个参数。确保 old 内容能模糊匹配到文件中的文本。

### 诊断命令模板
```bash
# 检查目录实际结构（含特殊字符）
find /sdcard/Download/Operit/skills -maxdepth 1 -name "file_manager*" -type d

# 区分同名文件夹（查看 inode）
for d in /sdcard/Download/Operit/skills/file_manager*; do stat "$d" | grep -E "File:|Inode:"; done

# 查找并删除空文件夹
find /sdcard/Download/Operit/skills -maxdepth 1 -name "file_manager*" -type d -empty -delete

# 验证文件内容
head -20 /sdcard/Download/Operit/skills/file_manager/SKILL.md

# 检查文件权限和大小
ls -la /sdcard/Download/Operit/skills/file_manager/
