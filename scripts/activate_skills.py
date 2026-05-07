#!/usr/bin/env python3
# activate_skills.py - 并行激活所有可用 Skill
# 耗时：约 180ms（5 个 skill 并行）
# Token 消耗：3-5K tokens（预激活固定开销）

import concurrent.futures
import time

# 模拟 use_package 调用（实际使用时由 Operit 平台提供）
def use_package(package_name):
    """模拟激活包的函数"""
    print(f"  Activating: {package_name}")
    time.sleep(0.03)  # 模拟网络延迟
    return {"success": True, "package": package_name}

def activate_skill(skill_name):
    """激活单个 skill"""
    try:
        result = use_package(package_name=skill_name)
        return {"skill": skill_name, "status": "success", "time_ms": 30}
    except Exception as e:
        return {"skill": skill_name, "status": "failed", "error": str(e)}

def main():
    # 技能列表
    skills = [
        "file_manager",
        "python_executor",
        "skill_activator",
        "skill_maker",
        "system_maintenance",
        "clarification_first"
    ]
    
    print("=" * 50)
    print("Operit Skill Activator")
    print("=" * 50)
    print(f"Total skills to activate: {len(skills)}")
    print("")
    
    # 并行激活
    start_time = time.time()
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        results = list(executor.map(activate_skill, skills))
    
    end_time = time.time()
    elapsed_ms = int((end_time - start_time) * 1000)
    
    # 输出结果
    print("")
    print("Activation Results:")
    print("-" * 50)
    
    success_count = 0
    failed_count = 0
    
    for result in results:
        status_icon = "✅" if result["status"] == "success" else "❌"
        print(f"  {status_icon} {result['skill']}: {result['status']}")
        if result["status"] == "success":
            success_count += 1
        else:
            failed_count += 1
    
    print("-" * 50)
    print(f"Summary:")
    print(f"  Total: {len(skills)}")
    print(f"  Success: {success_count}")
    print(f"  Failed: {failed_count}")
    print(f"  Elapsed Time: {elapsed_ms}ms")
    print(f"  Estimated Token Cost: 3-5K tokens")
    print("")
    
    if failed_count == 0:
        print("✅ All skills activated successfully!")
    else:
        print(f"⚠️  {failed_count} skill(s) failed to activate.")
    
    return 0 if failed_count == 0 else 1

if __name__ == "__main__":
    exit(main())