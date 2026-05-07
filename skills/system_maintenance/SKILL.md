---
name: system_maintenance
description: 系统维护工具：缓存清理、日志管理、系统诊断、存储优化
---

## 适用场景

- 清理系统缓存和临时文件
- 查看和分析系统/应用日志
- 诊断设备健康状态（存储/内存/CPU/电池/网络）
- 扫描大文件和重复文件
- 清理应用卸载残留
- 生成系统健康报告

## 执行步骤

### 1. 缓存清理
```
# 应用缓存
super_admin:shell: command="du -sh /sdcard/Android/data/*/cache 2>/dev/null | sort -hr | head -20"

# 缩略图缓存
super_admin:shell: command="du -sh /sdcard/DCIM/.thumbnails 2>/dev/null"

# 临时文件
super_admin:shell: command="find /sdcard -name "*.tmp" -o -name "*.temp" 2>/dev/null | head -50"

# 清理命令（需用户确认）
super_admin:shell: command="rm -rf /sdcard/Android/data/*/cache/* 2>/dev/null"
```

### 2. 日志管理
```
# 查看系统日志（logcat）
super_admin:shell: command="logcat -d -v time | tail -100"

# 导出日志到文件
super_admin:shell: command="logcat -d -v time > /sdcard/Download/system_log_$(date +%Y%m%d_%H%M%S).txt"

# 清理旧日志
super_admin:shell: command="find /sdcard/Download -name "*log*.txt" -mtime +7 -delete"

# 分析日志错误
super_admin:shell: command="logcat -d | grep -i "error\|exception\|crash" | tail -50"
```

### 3. 系统诊断
```
# 存储空间
super_admin:shell: command="df -h /sdcard"

# 内存状态
super_admin:shell: command="cat /proc/meminfo | head -10"

# CPU 信息
super_admin:shell: command="cat /proc/cpuinfo | grep "model name\|Processor\|cpu cores""

# 电池状态
super_admin:shell: command="dumpsys battery | grep -E "level|scale|temperature|voltage""

# 网络状态
super_admin:shell: command="ip addr show | grep -E "inet |state""
```

### 4. 大文件扫描
```
# 扫描大于 100MB 的文件
super_admin:shell: command="find /sdcard -type f -size +100M -exec ls -lh {} \; 2>/dev/null | sort -k5 -hr | head -20"

# 按目录统计大小
super_admin:shell: command="du -sh /sdcard/*/ 2>/dev/null | sort -hr | head -15"
```

### 5. 重复文件检测
```
# 基于 MD5 检测重复文件
super_admin:shell: command="find /sdcard/DCIM -type f -exec md5sum {} \; 2>/dev/null | sort | uniq -d -w32"

# 扫描同名文件
super_admin:shell: command="find /sdcard -type f -printf "%f\n" 2>/dev/null | sort | uniq -d | head -20"
```

### 6. 卸载残留清理
```
# 扫描空目录
super_admin:shell: command="find /sdcard/Android/data -type d -empty 2>/dev/null"

# 扫描无主文件
super_admin:shell: command="find /sdcard -name "*com.*" -type d 2>/dev/null | head -30"
```

### 7. 生成健康报告
```
# 综合诊断脚本
super_admin:shell: command="echo "=== 系统健康报告 ===" && date && echo && df -h /sdcard && echo && free -m && echo && uptime"
```

## 约束边界

- **清理操作必须用户确认**：删除文件前需列出清单并等待确认
- **不删除系统文件**：禁止操作 /system、/vendor、/data 等系统目录
- **保留最近文件**：不删除 7 天内的日志/缓存
- **大文件提示**：>100MB 文件删除前需二次确认
- **日志保留**：至少保留最近 3 条错误日志供诊断

## 期望输出

- 可清理空间预估
- 待清理文件清单（分类展示）
- 系统健康状态评分
- 异常警告（如存储空间不足 10%）
- 操作结果确认

## 可用工具

- super_admin:shell
- super_admin:terminal
- list_files
- read_file
- delete_file
- find_files
- system_tools:get_device_info
- system_tools:get_battery_status
- system_tools:get_storage_status

## 最佳实践

### 清理策略
| 类型 | 建议频率 | 注意事项 |
|------|----------|----------|
| 应用缓存 | 每周 1 次 | 清理后应用启动可能变慢 |
| 缩略图 | 每月 1 次 | 相册重新加载需要时间 |
| 临时文件 | 每周 1 次 | 确认无正在使用的临时文件 |
| 旧日志 | 每月 1 次 | 保留最近 7 天日志 |
| 卸载残留 | 卸载应用后 | 确认应用已完全卸载 |

### 诊断时机
- **存储空间 < 20%**：触发深度清理建议
- **内存占用 > 80%**：建议关闭后台应用
- **电池温度 > 40°C**：警告并建议暂停高负载任务
- **CPU 持续高负载**：检查异常进程

### 安全规范
- 删除前备份重要数据
- 系统目录只读不写
- 批量删除前先列出清单
- 单次删除文件数 > 100 时需分批确认

## 故障排查

### 常见问题 Q&A

**Q: 清理后空间没有释放？**
A: Android 媒体存储有缓存延迟。等待 30 秒或重启设备刷新。

**Q: 某些目录无法访问？**
A: Android 11+ 限制访问 /Android/data 目录。需要特殊权限或 ADB。

**Q: logcat 输出为空？**
A: 部分设备需要 root 权限。尝试 `logcat -d` 或检查开发者选项。

**Q: 清理后应用异常？**
A: 某些应用缓存包含重要数据。建议白名单保护常用应用。

### 诊断命令模板
```bash
# 完整存储分析
du -ah /sdcard | sort -rh | head -50

# 查找最大文件
find /sdcard -type f -exec ls -lh {} \; 2>/dev/null | sort -k5 -hr | head -20

# 检查日志错误
logcat -d | grep -iE "error|exception|fatal|crash" | tail -100

# 电池健康度
dumpsys battery | grep -E "level|temperature|voltage|health"

# 内存压力
cat /proc/meminfo | grep -E "MemTotal|MemFree|MemAvailable|Buffers|Cached"

# 网络诊断
ping -c 4 8.8.8.8 && nslookup google.com
```

### 清理脚本模板
```bash
#!/system/bin/sh
# 安全清理脚本

# 1. 应用缓存（>7 天）
find /sdcard/Android/data/*/cache -type f -mtime +7 -delete

# 2. 缩略图（>30 天）
find /sdcard/DCIM/.thumbnails -type f -mtime +30 -delete

# 3. 临时文件
find /sdcard -name "*.tmp" -o -name "*.temp" -mtime +3 -delete

# 4. 旧日志
find /sdcard/Download -name "*log*.txt" -mtime +7 -delete

echo "清理完成"
```

## 快捷命令

### 一键诊断
```
"系统诊断" → 执行完整健康检查
"存储分析" → 扫描存储空间使用情况
"内存状态" → 查看 RAM 使用情况
"电池健康" → 检查电池状态
"网络测试" → 测试网络连接
```

### 清理指令
```
"清理缓存" → 扫描可清理缓存（需确认）
"清理日志" → 删除 7 天前日志
"清理临时文件" → 删除.tmp/.temp 文件
"深度清理" → 全盘扫描可删除文件（需确认）
```

### 报告生成
```
"生成健康报告" → 输出系统健康评分
"导出日志" → 保存 logcat 到文件
"扫描大文件" → 列出>100MB 的文件
```

---

## 版本历史

- v1.0 (2026-05-06): 初始版本，包含缓存清理、日志管理、系统诊断
