---
name: skill_maker
description: Skill 制作辅助工具，提供标准化模板、最佳实践和避坑指南
---

## 适用场景

- 快速创建新 Skill 文档
- 复用已验证的 Skill 结构
- 避免常见配置错误
- 统一 Skill 风格规范
- 批量制作 Skill 时的模板参考

## 执行步骤

### 0. 创建前预检查（必需）
```
# 清理空目录和特殊字符目录
shell: command="find /sdcard/Download/Operit/skills -maxdepth 1 -type d -empty -delete"

# 检查是否已存在同名目录
shell: command="ls -d /sdcard/Download/Operit/skills/<skill_name>* 2>/dev/null"

# 如存在多个，先清理再创建
```

### 1. 创建 Skill 目录
```
shell: command="mkdir -p /sdcard/Download/Operit/skills/<skill_name>"
```

### 2. 使用模板创建 SKILL.md
```
apply_file: type="create", path="/sdcard/Download/Operit/skills/<skill_name>/SKILL.md", new="<模板内容>"
```

### 3. 验证 Skill 结构
```
shell: command="ls -la /sdcard/Download/Operit/skills/<skill_name>/"
```

### 4. 测试 Skill 加载
```
operit_editor:ping_mcp: package_name="<skill_name>"
```

### 5. 激活 Skill
```
use_package: package_name="<skill_name>"
```

## 约束边界

- 不覆盖已存在的 Skill（除非用户明确确认）
- Skill 名称只允许小写字母、数字、下划线
- 必须包含 SKILL.md 文件
- 建议文件大小控制在 5KB 以内

## 期望输出

- Skill 目录创建确认
- SKILL.md 内容验证
- 系统识别状态
- 功能测试结果

## 可用工具

- super_admin:shell
- super_admin:terminal
- apply_file
- read_file
- list_files
- operit_editor:ping_mcp
- use_package

## 标准模板

### 基础模板（复制使用）
```markdown
---
name: <skill_name>
description: <一句话描述功能>
---

## 适用场景

- <场景 1>
- <场景 2>
- <场景 3>

## 执行步骤

### 1. <操作名称>
```
<工具调用示例>
```

## 约束边界

- <限制 1>
- <限制 2>

## 期望输出

- <输出项 1>
- <输出项 2>

## 可用工具

- <工具 1>
- <工具 2>

## 最佳实践

### <分类>
- <建议 1>
- <建议 2>

## 故障排查

### 常见问题 Q&A

**Q: <问题>？**
A: <解答>

### 诊断命令模板
```bash
# <命令说明>
<命令内容>
```
```

## 最佳实践

### 命名规范
| 类型 | 推荐格式 | 示例 |
|------|----------|------|
| Skill 名称 | 小写 + 下划线 | file_manager, python_executor |
| 目录名称 | 与 name 字段一致 | /skills/file_manager/ |
| 文件名称 | SKILL.md 或 skill.md | SKILL.md（推荐大写） |

### 创建前检查清单（必需）
创建新 skill 前逐项确认：
- [ ] 运行 `pre_create_check.sh` 清理环境
- [ ] 确认无同名目录存在
- [ ] 确认名称不含空格/特殊字符
- [ ] 使用 `mkdir -p` 时路径字符串无尾随空格
- [ ] 创建后立即验证目录结构

### 防重复创建规范
```bash
# 错误做法（可能产生重复）
mkdir -p /sdcard/Download/Operit/skills/$NAME

# 正确做法（先检查后创建）
if [ -d "/sdcard/Download/Operit/skills/$NAME" ]; then
  echo "目录已存在，跳过创建"
else
  mkdir -p "/sdcard/Download/Operit/skills/$NAME"
fi
```

### 内容结构
- **必填章节**：适用场景、执行步骤、约束边界、期望输出、可用工具
- **推荐章节**：最佳实践、故障排查
- **可选章节**：示例代码、依赖说明、版本历史

### 避坑指南
| 问题 | 原因 | 解决方案 |
|------|------|----------|
| Skill 无法识别 | SKILL.md 位置错误 | 必须放在/skills/<name>/目录内 |
| 同名冲突 | 目录名含特殊字符 | 用 find+stat 检查 inode 区分 |
| 工具调用失败 | 包未激活 | 先用 use_package 激活 |
| 文件更新失败 | apply_file 参数错误 | replace 模式需 path+old+new 三个参数 |
| 显示重复文件夹 | 名称含换行符/空格 | 删除空的那个文件夹 |
| **创建后出现重复目录** | **路径字符串含尾随空格** | **创建前运行 pre_create_check.sh** |
| **多次创建同一 skill** | **重试时路径微差** | **先检查是否存在再创建** |

### 验证清单
创建 Skill 后逐项确认：
- [ ] 目录结构：/sdcard/Download/Operit/skills/<name>/SKILL.md
- [ ] frontmatter：包含 name 和 description
- [ ] 章节完整：至少 5 个必填章节
- [ ] 工具列表：列出的工具确实可用
- [ ] ping 测试：operit_editor:ping_mcp 返回成功
- [ ] 功能测试：至少执行一个示例命令

## 故障排查

### 常见问题 Q&A

**Q: Skill 创建后无法识别？**
A: 检查目录结构是否正确。必须是/skills/<name>/SKILL.md，不能直接放在/skills/根目录。

**Q: 如何确认 Skill 是否加载成功？**
A: 使用 operit_editor:ping_mcp: package_name="<name>" 探测。返回 success:true 即成功。

**Q: 多个同名文件夹怎么办？**
A: 用 find 命令检查 inode，删除空的那个。通常是名称含特殊字符导致。

**Q: apply_file 更新文件报错？**
A: replace 模式必须提供 path、old、new 三个参数。old 内容需能模糊匹配到文件中的文本。

**Q: 如何批量制作多个 Skill？**
A: 先制作一个模板 Skill，然后用 shell 脚本批量复制修改。注意每个 Skill 的 name 字段要唯一。

### 诊断命令模板
```bash
# 检查 Skill 目录结构
find /sdcard/Download/Operit/skills -maxdepth 2 -name "SKILL.md"

# 验证 Skill 名称唯一性
ls -la /sdcard/Download/Operit/skills/ | /system/bin/grep "^d"

# 检查 SKILL.md 内容
head -5 /sdcard/Download/Operit/skills/<name>/SKILL.md

# 测试 Skill 加载
# 在对话中调用：operit_editor:ping_mcp: package_name="<name>"

# 清理空文件夹
find /sdcard/Download/Operit/skills -maxdepth 1 -type d -empty -delete
```

### 快速启动脚本
```bash
# 一键创建 Skill 框架
create_skill() {
  NAME=$1
  mkdir -p /sdcard/Download/Operit/skills/$NAME
  cat > /sdcard/Download/Operit/skills/$NAME/SKILL.md << 'TEMPLATE'
---
name: $NAME
description: <描述>
---

## 适用场景
- <场景>

## 执行步骤
### 1. <操作>
```
<工具调用>
```

## 约束边界
- <限制>

## 期望输出
- <输出>

## 可用工具
- <工具>
TEMPLATE
  echo "Skill '$NAME' created successfully"
}
```
