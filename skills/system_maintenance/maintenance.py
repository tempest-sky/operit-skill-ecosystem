#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
System Maintenance Tool - 系统维护工具
功能：缓存清理、日志管理、系统诊断、存储优化
"""

import os
import subprocess
import json
from datetime import datetime

class SystemMaintenance:
    def __init__(self):
        self.sdcard = "/sdcard"
        self.results = {}
    
    def run_shell(self, command, timeout=30):
        """执行 shell 命令"""
        try:
            result = subprocess.run(
                command, 
                shell=True, 
                capture_output=True, 
                text=True, 
                timeout=timeout
            )
            return {
                "success": result.returncode == 0,
                "output": result.stdout.strip(),
                "error": result.stderr.strip(),
                "exit_code": result.returncode
            }
        except subprocess.TimeoutExpired:
            return {"success": False, "error": "命令执行超时", "exit_code": -1}
        except Exception as e:
            return {"success": False, "error": str(e), "exit_code": -1}
    
    def scan_storage(self):
        """扫描存储空间"""
        cmd = "df -h /sdcard"
        result = self.run_shell(cmd)
        
        # 解析存储信息
        info = {"total": "N/A", "used": "N/A", "free": "N/A", "usage": "N/A"}
        if result["success"] and result["output"]:
            lines = result["output"].split("\n")
            if len(lines) >= 2:
                parts = lines[1].split()
                if len(parts) >= 5:
                    info = {
                        "total": parts[1],
                        "used": parts[2],
                        "free": parts[3],
                        "usage": parts[4]
                    }
        
        return {"command": cmd, **result, "storage_info": info}
    
    def scan_cache(self):
        """扫描可清理缓存"""
        cache_dirs = [
            "/sdcard/Android/data/*/cache",
            "/sdcard/DCIM/.thumbnails",
            "/sdcard/Tencent/MicroMsg/*/cache",
        ]
        
        total_size = 0
        cache_list = []
        
        for pattern in cache_dirs:
            cmd = f"du -sh {pattern} 2>/dev/null"
            result = self.run_shell(cmd)
            if result["success"] and result["output"]:
                for line in result["output"].split("\n"):
                    if line.strip():
                        parts = line.split()
                        if len(parts) >= 2:
                            size_str = parts[0]
                            path = parts[1] if len(parts) > 1 else "N/A"
                            cache_list.append({"path": path, "size": size_str})
        
        return {"cache_dirs": cache_list, "total_dirs": len(cache_list)}
    
    def scan_large_files(self, min_size_mb=100):
        """扫描大文件"""
        cmd = f'find /sdcard -type f -size +{min_size_mb}M -exec ls -lh {{}} \\; 2>/dev/null | sort -k5 -hr | head -20'
        result = self.run_shell(cmd, timeout=60)
        
        files = []
        if result["success"] and result["output"]:
            for line in result["output"].split("\n"):
                if line.strip():
                    parts = line.split()
                    if len(parts) >= 9:
                        files.append({
                            "size": parts[4],
                            "date": parts[5],
                            "path": " ".join(parts[8:])
                        })
        
        return {"command": cmd, **result, "large_files": files, "count": len(files)}
    
    def scan_logs(self):
        """扫描日志文件"""
        cmd = 'find /sdcard/Download -name "*log*.txt" -o -name "*.log" 2>/dev/null | head -50'
        result = self.run_shell(cmd)
        
        logs = []
        if result["success"] and result["output"]:
            logs = result["output"].split("\n")
        
        return {"log_files": logs, "count": len(logs)}
    
    def get_system_log(self, lines=50):
        """获取系统日志"""
        cmd = f"logcat -d -v time | tail -{lines}"
        result = self.run_shell(cmd)
        return {"command": cmd, **result}
    
    def get_battery_status(self):
        """获取电池状态"""
        cmd = "dumpsys battery | grep -E 'level|scale|temperature|voltage|health'"
        result = self.run_shell(cmd)
        
        info = {}
        if result["success"] and result["output"]:
            for line in result["output"].split("\n"):
                if ":" in line:
                    key, val = line.split(":", 1)
                    info[key.strip()] = val.strip()
        
        return {"command": cmd, **result, "battery_info": info}
    
    def get_memory_status(self):
        """获取内存状态"""
        cmd = "cat /proc/meminfo | head -10"
        result = self.run_shell(cmd)
        
        info = {}
        if result["success"] and result["output"]:
            for line in result["output"].split("\n"):
                if ":" in line:
                    key, val = line.split(":", 1)
                    info[key.strip()] = val.strip()
        
        return {"command": cmd, **result, "memory_info": info}
    
    def find_empty_dirs(self):
        """查找空目录"""
        cmd = "find /sdcard/Android/data -type d -empty 2>/dev/null | head -50"
        result = self.run_shell(cmd)
        
        dirs = []
        if result["success"] and result["output"]:
            dirs = result["output"].split("\n")
        
        return {"empty_dirs": dirs, "count": len(dirs)}
    
    def generate_health_report(self):
        """生成系统健康报告"""
        report = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "storage": self.scan_storage(),
            "battery": self.get_battery_status(),
            "memory": self.get_memory_status(),
            "cache": self.scan_cache(),
            "large_files": self.scan_large_files(100),
            "logs": self.scan_logs()
        }
        
        # 计算健康评分（简化版）
        score = 100
        storage_info = report["storage"].get("storage_info", {})
        usage_str = storage_info.get("usage", "0%")
        try:
            usage_percent = int(usage_str.replace("%", ""))
            if usage_percent > 90:
                score -= 30
            elif usage_percent > 80:
                score -= 15
            elif usage_percent > 70:
                score -= 5
        except:
            pass
        
        report["health_score"] = max(0, min(100, score))
        report["health_level"] = (
            "优秀" if score >= 90 else
            "良好" if score >= 75 else
            "一般" if score >= 60 else
            "需优化"
        )
        
        return report
    
    def clean_cache(self, confirm=False):
        """清理缓存（需确认）"""
        if not confirm:
            return {"status": "pending", "message": "需要用户确认后才能执行清理"}
        
        commands = [
            "find /sdcard/Android/data/*/cache -type f -mtime +7 -delete 2>/dev/null",
            "find /sdcard/DCIM/.thumbnails -type f -mtime +30 -delete 2>/dev/null",
            "find /sdcard -name '*.tmp' -o -name '*.temp' -mtime +3 -delete 2>/dev/null"
        ]
        
        results = []
        for cmd in commands:
            result = self.run_shell(cmd)
            results.append({"command": cmd, **result})
        
        return {"status": "completed", "results": results}

def main():
    maint = SystemMaintenance()
    
    # 生成健康报告
    report = maint.generate_health_report()
    
    # 输出 JSON 结果
    print(json.dumps(report, ensure_ascii=False, indent=2, default=str))

if __name__ == "__main__":
    main()
