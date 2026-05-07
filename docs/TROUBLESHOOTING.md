# 故障排查手册

## Skill 相关问题

### 1. Skill 不显示在列表中

**症状：** AI 无法识别已安装的 skill

**排查步骤：**

```bash
# 1. 检查目录结构
ls -la /sdcard/Download/Operit/skills/<skill_name>/

# 2. 确认 SKILL.md 存在
cat /sdcard/Download/Operit/skills/<skill_name>/SKILL.md

# 3. 检查元数据（前 40 行）
head -n 40 /sdcard/Download/Operit/skills/<skill_name>/SKILL.md | grep -E "^(name|description):"
```

**常见原因：**
- 缺少 `SKILL.md` 文件
- `SKILL.md` 中缺少 `name:` 或 `description:` 字段
- 目录名称与 skill 名称不一致

**解决方案：**
```bash
# 修复目录结构
mv /sdcard/Download/Operit/skills/wrong_name /sdcard/Download/Operit/skills/correct_name

# 添加元数据
echo "---
name: my_skill
description: 我的技能描述
---" > /sdcard/Download/Operit/skills/my_skill/SKILL.md
```

### 2. Skill 重名冲突

**症状：** 多个 skill 使用相同名称，导致调用混乱

**排查步骤：**
```bash
# 列出所有 skill 目录
ls /sdcard/Download/Operit/skills/

# 检查 SKILL.md 中的 name 字段
grep "^name:" /sdcard/Download/Operit/skills/*/SKILL.md
```

**解决方案：**
- 重命名冲突的 skill 目录
- 修改 `SKILL.md` 中的 `name:` 字段确保唯一性

### 3. Skill 激活失败

**症状：** `use_package` 报错或 skill 无法使用

**排查步骤：**
```bash
# 测试 skill 是否可加载
# 使用 operit_editor:ping_mcp 工具
```

**常见原因：**
- `SKILL.md` 格式错误
- 执行步骤描述不清晰
- 依赖的包未激活

**解决方案：**
- 检查 `SKILL.md` 语法（YAML frontmatter + Markdown 正文）
- 确保执行步骤包含明确的工具调用指令
- 激活依赖包：`use_package(package_name="dependency_name")`

## 多模型配置问题

### 1. 输出被截断

**症状：** 模型回复不完整，内容被截断

**排查步骤：**
```bash
# 检查当前功能绑定的 max_tokens
# 使用 operit_editor:get_function_model_config function_type="CHAT"
```

**解决方案：**
```json
// 更新模型配置
{
  "max_tokens_enabled": true,
  "max_tokens": 8192  // 根据模型官方上限设置
}
```

**各模型推荐值：**
| 模型 | max_tokens | 上下文长度 |
|------|------------|------------|
| qwen3.5-plus | 8192 | 256K/384K |
| deepseek-v4-flash | 8192 | 128K/256K |
| glm-4-flash | 4096 | 64K/128K |

### 2. 多模型同时运行消耗 Token

**症状：** Token 消耗异常高

**真相：** 多模型架构为**串行按需调用**，不会同时运行

**验证方法：**
- 检查功能绑定关系：每个功能仅绑定一个模型配置
- 监控 Token 消耗：仅在实际使用 SUMMARY/GREP/TRANSLATION 等功能时才会调用对应模型

**优化建议：**
- 合理设置 `max_tokens` 避免浪费
- 使用上下文总结降低 token 消耗
- 预激活 skill 的 3-5K tokens 是固定开销，无法避免

### 3. 模型连接失败

**症状：** `test_model_config_connection` 报错

**排查步骤：**
```bash
# 1. 检查 API Key 是否设置
# 2. 检查 endpoint URL 是否正确
# 3. 检查网络连接
```

**常见错误：**
- API Key 过期或无效
- endpoint URL 拼写错误
- 防火墙/代理阻止连接

**解决方案：**
- 更新 API Key
- 参考官方文档确认 endpoint URL
- 检查网络设置

## 角色卡问题

### 1. 角色卡设定不生效

**症状：** AI 回复不符合角色卡人设

**排查步骤：**
```bash
# 1. 检查角色卡绑定
# 使用 extended_chat:list_chats 查看当前对话绑定的角色卡

# 2. 检查上下文总结配置
# 使用 operit_editor:get_context_summary_config function_type="CHAT"
```

**常见原因：**
- 消息数总结阈值过低（默认 16 条）
- 长对话触发多次总结，稀释 system prompt
- 角色卡未正确绑定到当前对话

**解决方案：**
```json
// 调整总结阈值
{
  "summary_message_count_threshold": 32  // 从 16 调整至 32
}
```

**验证方法：**
- 新建对话并绑定角色卡
- 发送测试消息："你总是喜欢用这种方式确认我是否在线，路明非。"
- 检查回复是否符合人设

### 2. 多个角色卡冲突

**症状：** 存在多个同名角色卡，AI 行为不稳定

**排查步骤：**
```bash
# 列出所有角色卡
# 使用 extended_chat:list_character_cards
```

**解决方案：**
- 删除或重命名冲突的角色卡
- 确保每个角色卡有唯一的 `name` 字段
- 在当前对话中明确绑定目标角色卡

## 预防机制问题

### 1. pre_create_check.sh 报错

**症状：** 创建新 skill 时检查脚本失败

**错误代码含义：**
- `exit 1`：Skill 已存在（重名）
- `exit 2`：缺少 SKILL.md 文件
- `exit 0`：检查通过

**解决方案：**
- 重命名 skill 目录避免重名
- 确保 `SKILL.md` 文件存在且格式正确

### 2. 激活脚本耗时过长

**症状：** `activate_skills.py` 运行超过 1 秒

**排查步骤：**
```bash
# 检查 skill 数量
ls /sdcard/Download/Operit/skills/ | wc -l

# 检查网络延迟
ping api.deepseek.com
```

**优化建议：**
- 限制激活的 skill 数量（仅激活常用 skill）
- 使用并行执行（ThreadPoolExecutor）
- 检查网络连接稳定性

## 性能优化建议

### 1. 降低 Token 消耗

- 调整 `max_tokens` 到合理值（非越大越好）
- 启用上下文总结（`enable_summary: true`）
- 设置合适的总结阈值（`summary_token_threshold: 0.7`）

### 2. 提升响应速度

- 预激活常用 skill（3-5K tokens 固定开销）
- 使用并行激活（`ThreadPoolExecutor`）
- 减少不必要的多模型调用

### 3. 保持角色卡稳定性

- 设置 `summary_message_count_threshold: 32`
- 长对话定期新建（每 50-100 条消息）
- 避免频繁切换角色卡

---

**文档版本：** 1.0  
**最后更新：** 2026-05-08

（——日志记录：故障排查手册生成完成，覆盖常见问题场景。）