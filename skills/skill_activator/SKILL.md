---
name: skill_activator
description: Skill 激活器：一键扫描并激活所有可用 skill，支持智能识别用户意图
---

## 适用场景

- 用户说"激活 skill"时自动响应
- 批量激活 skills 目录下所有可用 skill
- 快速加载新安装的 skill
- 避免重复对话浪费算力

## 执行步骤

### 0. 激活 super_admin 包（必需）
```
use_package: package_name="super_admin"
```

### 1. 扫描可用 skill
```
super_admin:shell: command="ls -d /sdcard/Download/Operit/skills/*/ | grep -v 'skill_activator'"
```

### 2. 验证 SKILL.md 存在
```
super_admin:shell: command="find /sdcard/Download/Operit/skills -maxdepth 2 -name 'SKILL.md' | grep -v 'skill_activator'"
```

### 3. 激活单个 skill
```
use_package: package_name="<skill_name>"
```

### 4. 批量激活（并行调用）
```
use_package: package_name="skill_1"
use_package: package_name="skill_2"
use_package: package_name="skill_3"
```

### 5. 返回激活结果
```
输出：已激活 X 个 skill，列表：[...]
```

## 约束边界

- 不激活自身（skill_activator）
- 不激活已激活的 skill（避免重复）
- 仅扫描 /sdcard/Download/Operit/skills 目录
- 必须包含 SKILL.md 才视为有效 skill
- 激活失败时记录日志但不中断

## 期望输出

- 扫描到的 skill 数量
- 成功激活的 skill 列表
- 激活失败的 skill 列表（如有）
- 总耗时

## 可用工具

- super_admin:shell
- super_admin:terminal
- use_package
- list_files

## 最佳实践

### 触发条件
| 用户语句 | 响应动作 |
|----------|----------|
| "激活 skill" | 激活全部可用 skill |
| "激活 xxx skill" | 仅激活指定 skill |
| "还有多少 skill 没激活" | 扫描并报告未激活数量 |
| "刷新 skill 列表" | 重新扫描并激活新 skill |

### 性能优化
- 使用 shell 命令批量扫描，避免逐层遍历
- 并行调用 use_package 激活多个 skill
- 缓存已激活列表，避免重复激活
- 超时限制：单个 skill 激活不超过 5 秒

### 错误处理
- 目录不存在：提示用户检查路径
- SKILL.md 缺失：跳过该 skill 并记录
- 激活失败：继续尝试下一个，最后汇总报告

## 故障排查

### 常见问题 Q&A

**Q: 为什么某些 skill 没有被激活？**
A: 检查该 skill 目录是否包含 SKILL.md 文件。没有该文件会被视为无效 skill。

**Q: 激活后工具不可用？**
A: 某些 skill 需要额外依赖。查看该 skill 的 SKILL.md 中的"可用工具"章节。

**Q: 如何确认 skill 已激活？**
A: 使用 operit_editor:ping_mcp: package_name="<skill_name>" 探测。

**Q: 激活过程卡住？**
A: 检查是否有 skill 的 SKILL.md 过大或包含循环依赖。跳过问题 skill 继续激活。

### 诊断命令模板
```bash
# 扫描所有有效 skill
find /sdcard/Download/Operit/skills -maxdepth 2 -name "SKILL.md"

# 列出 skill 目录
ls -d /sdcard/Download/Operit/skills/*/

# 检查已激活的 skill
# 在对话中尝试调用该 skill 的工具

# 清理无效 skill 目录
find /sdcard/Download/Operit/skills -maxdepth 1 -type d -empty -delete
```

### 快速激活脚本
```bash
# 一键激活所有 skill（排除自身）
for dir in /sdcard/Download/Operit/skills/*/; do
  name=$(basename "$dir")
  if [ "$name" != "skill_activator" ] && [ -f "$dir/SKILL.md" ]; then
    echo "Activating: $name"
    # 在对话中调用：use_package(package_name="$name")
  fi
done
```

## 自动化触发规则

### 意图识别关键词
- "激活 skill"
- "加载 skill"
- "启用 skill"
- "打开 skill"
- "skill 激活"
- "激活所有 skill"

### 执行逻辑
1. 检测到上述关键词 → 自动调用本 skill
2. 扫描 skills 目录
3. 过滤已激活 skill（可选）
4. 并行激活所有有效 skill
5. 返回结果汇总

---

## 版本历史

- v1.0 (2026-05-06): 初始版本，支持批量激活
