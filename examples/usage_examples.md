# 使用示例

## 1. 文件管理 (file_manager)

### 示例 1：列出目录文件

```markdown
用户：列出 /sdcard/Download 目录下的所有文件。

AI: 收到。正在列出目录内容。

[工具调用]
list_files(path="/sdcard/Download")

[结果]
- file1.txt
- file2.pdf
- Images/
- Documents/
```

### 示例 2：移动文件

```markdown
用户：把 /sdcard/Download/test.txt 移动到 /sdcard/Download/backup/

AI: 收到。正在移动文件。

[工具调用]
move_file(source="/sdcard/Download/test.txt", destination="/sdcard/Download/backup/test.txt")

[结果]
文件移动成功。
```

---

## 2. Python 执行 (python_executor)

### 示例 1：运行 Python 脚本

```markdown
用户：计算 1 到 100 的和。

AI: 收到。正在执行 Python 代码。

[工具调用]
code_runner(language="python", code="print(sum(range(1, 101)))")

[结果]
5050
```

### 示例 2：数据处理

```markdown
用户：帮我解析这个 JSON 数据并提取所有用户名。

AI: 收到。正在执行 Python 脚本。

[工具调用]
code_runner(
  language="python",
  code="""
import json
data = '{"users": [{"name": "Alice"}, {"name": "Bob"}]}'
obj = json.loads(data)
print([u['name'] for u in obj['users']])
"""
)

[结果]
['Alice', 'Bob']
```

---

## 3. 技能激活器 (skill_activator)

### 示例：一键激活所有 skill

```markdown
用户：激活我所有的 skill。

AI: 收到。正在扫描并激活可用技能。

[工具调用]
use_package(package_name="skill_activator")

[结果]
✅ file_manager: 已激活
✅ python_executor: 已激活
✅ skill_maker: 已激活
✅ system_maintenance: 已激活
✅ clarification_first: 已激活

耗时：180ms
```

---

## 4. Skill 制作 (skill_maker)

### 示例：创建新 skill

```markdown
用户：我想创建一个新的 skill，用于天气查询。

AI: 收到。正在生成 skill 模板。

[工具调用]
skill_maker:generate_template(skill_name="weather_query")

[结果]
已生成以下文件：
/sdcard/Download/Operit/skills/weather_query/SKILL.md

请在 SKILL.md 中补充：
1. 执行步骤（如何调用天气 API）
2. 约束边界（支持的格式、频率限制）
3. 故障排查（API 失败时的处理）
```

---

## 5. 系统维护 (system_maintenance)

### 示例 1：清理缓存

```markdown
用户：清理系统缓存。

AI: 收到。正在执行缓存清理。

[工具调用]
system_maintenance:clean_cache()

[结果]
已清理缓存：128MB
释放空间：256MB
```

### 示例 2：系统诊断

```markdown
用户：检查系统状态。

AI: 收到。正在运行系统诊断。

[工具调用]
system_maintenance:diagnose()

[结果]
✅ 存储空间：充足 (2.3GB 可用)
✅ 内存使用：正常 (45%)
✅ 网络连接：稳定
⚠️  缓存大小：建议清理 (512MB)
```

---

## 6. 澄清优先 (clarification_first)

### 示例：关键信息缺失时暂停

```markdown
用户：帮我删除那个文件。

AI: ……我需要更多信息。

[clarification_first 策略触发]

AI: 请指定要删除的文件路径。是 `/sdcard/Download/test.txt` 还是其他文件？
删除操作不可逆，请确认。
```

---

## 7. 多模型协作

### 示例 1：对话 + 总结

```markdown
用户：（长对话 50 条消息后）总结一下我们刚才讨论的内容。

AI: 收到。正在调用 SUMMARY 功能（使用 deepseek 模型）。

[内部调用]
- CHAT 功能：qwen3.5-plus（默认）
- SUMMARY 功能：deepseek-v4-flash（按需调用）

[结果]
本次对话主要讨论了以下内容：
1. Skill 生态系统架构设计
2. 多模型配置优化
3. 角色卡生效问题排查
...
```

### 示例 2：对话 + 翻译

```markdown
用户：把这句话翻译成英文："你好，世界"

AI: 收到。正在调用 TRANSLATION 功能（使用智谱翻译模型）。

[内部调用]
- TRANSLATION 功能：glm-4-flash

[结果]
"Hello, World"
```

---

## 8. 预防机制

### 示例：创建 skill 前检查

```bash
# 运行预防检查脚本
bash scripts/pre_create_check.sh my_new_skill

# 输出
[INFO] Starting pre-create check for skill: my_new_skill
[SUCCESS] No naming conflict detected.
[SUCCESS] Parent directory exists: /sdcard/Download/Operit/skills
[SUCCESS] Sufficient disk space: 2048000KB available
[SUCCESS] Pre-create check passed for skill: my_new_skill
```

---

## 9. 完整工作流示例

### 场景：自动化数据处理

```markdown
用户：我有一个 CSV 文件在 /sdcard/Download/data.csv，帮我：
1. 读取内容
2. 计算平均值
3. 生成图表
4. 保存到 /sdcard/Download/result.png

AI: 收到。正在执行多步骤任务。

**步骤 1：检查文件**
[工具调用] file_exists(path="/sdcard/Download/data.csv")
[结果] 文件存在

**步骤 2：读取并计算**
[工具调用] code_runner(language="python", code="...")
[结果] 平均值：42.5

**步骤 3：生成图表**
[工具调用] code_runner(language="python", code="...matplotlib 代码...")
[结果] 图表已生成

**步骤 4：确认保存**
[工具调用] file_exists(path="/sdcard/Download/result.png")
[结果] 文件存在

✅ 任务完成。结果已保存到 /sdcard/Download/result.png
```

---

**文档版本：** 1.0  
**最后更新：** 2026-05-08

（——日志记录：使用示例生成完成，覆盖所有 skill 和多模型协作场景。）