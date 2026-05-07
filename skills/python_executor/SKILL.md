---
name: python_executor
description: Python 代码执行技能，支持多语言脚本运行、快速测试、自动化脚本和教学演示
---

## 适用场景

- Python 代码快速测试与验证
- 自动化脚本执行
- 数据处理与分析
- 算法演示与教学
- 文件批处理任务
- API 请求测试

## 执行步骤

### 1. 执行 Python 代码
```
code_runner: language="python", code="print('Hello World')"
```

### 2. 执行 Python 文件
```
code_runner: language="python", file_path="/sdcard/Download/script.py"
```

### 3. 执行其他语言（可选）
```
code_runner: language="javascript", code="console.log('Hello')"
code_runner: language="ruby", code="puts 'Hello'"
code_runner: language="go", code="package main; func main() { println(\"Hello\") }"
```

### 4. 读取外部 Python 文件后执行
```
read_file: path="/sdcard/Download/script.py"
code_runner: language="python", code="<文件内容>"
```

### 5. 带参数执行
```
code_runner: language="python", code="import sys; print(sys.argv)"
```

## 约束边界

- 不执行恶意代码（系统调用、网络攻击、文件破坏等）
- 不访问系统敏感目录（/system、/vendor 等）
- 代码执行超时限制：默认 30 秒
- 不支持交互式输入（input() 会阻塞）
- 大文件处理（>50MB）需提前确认
- 不支持需要 GUI 的代码

## 期望输出

- 代码执行结果（stdout）
- 错误信息（stderr，如有）
- 执行耗时
- 退出码

## 可用工具

- code_runner
- read_file
- read_file_part
- write_file
- delete_file
- list_files
- find_files
- super_admin:shell
- super_admin:terminal

## 最佳实践

### 代码安全规范
| 场景 | 推荐做法 | 注意事项 |
|------|----------|----------|
| 外部代码 | 执行前先读取审查 | 防止恶意代码注入 |
| 文件操作 | 限制在/sdcard/Download 内 | 避免误删系统文件 |
| 网络请求 | 确认目标 URL 可信 | 防止数据泄露 |
| 长时间运行 | 设置超时或分块执行 | 避免会话卡死 |

### 性能优化
- 小代码片段直接用 code 参数执行
- 大脚本先用 read_file 读取再执行
- 批量处理用循环而非多次调用
- 复杂任务拆分为多个小脚本

### 依赖管理
- 标准库：直接可用
- 第三方库：需确认运行环境是否安装
- 自定义模块：放在同一目录或指定路径
- 虚拟环境：当前不支持，需用系统 Python

## 故障排查

### 常见问题 Q&A

**Q: 代码执行超时怎么办？**
A: 默认超时 30 秒。优化代码逻辑或拆分为多个小任务。避免无限循环。

**Q: 为什么 import 某些库失败？**
A: 运行环境可能未安装该库。先用 shell 检查：`python3 -c "import 库名"`

**Q: code_runner 支持哪些语言？**
A: Python、JavaScript、Ruby、Go、Rust、C、C++。优先使用 Python。

**Q: 如何调试代码错误？**
A: 在代码中添加 print 语句输出中间变量。或用 try-except 捕获异常。

**Q: 执行结果被截断？**
A: 输出过长会被限制。改用文件输出：将结果写入文件再读取。

### 诊断命令模板
```bash
# 检查 Python 环境
python3 --version

# 检查已安装的库
pip3 list | /system/bin/grep 库名

# 测试代码执行
python3 -c "print('Test OK')"

# 查看脚本语法
python3 -m py_compile /sdcard/Download/script.py

# 执行并计时
time python3 /sdcard/Download/script.py
```

### 安全审查清单
执行外部代码前确认：
- [ ] 代码来源可信
- [ ] 无系统调用（os.system、subprocess 等）
- [ ] 无网络请求（除非明确需要）
- [ ] 文件操作路径安全
- [ ] 无无限循环风险
