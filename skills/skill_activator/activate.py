#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Skill Activator - 自动扫描并激活所有可用 skill
"""

import os
import json

SKILLS_DIR = "/sdcard/Download/Operit/skills"
SELF_NAME = "skill_activator"

def scan_skills():
    """扫描有效 skill 目录"""
    skills = []
    if not os.path.exists(SKILLS_DIR):
        return skills
    
    for item in os.listdir(SKILLS_DIR):
        if item == SELF_NAME:
            continue
        item_path = os.path.join(SKILLS_DIR, item)
        if os.path.isdir(item_path):
            skill_md = os.path.join(item_path, "SKILL.md")
            if os.path.exists(skill_md):
                skills.append(item)
    
    return sorted(skills)

def get_activation_commands(skills):
    """生成 use_package 调用命令列表"""
    commands = []
    for skill in skills:
        commands.append({
            "tool": "use_package",
            "params": {"package_name": skill}
        })
    return commands

def main():
    skills = scan_skills()
    
    result = {
        "found": len(skills),
        "skills": skills,
        "commands": get_activation_commands(skills)
    }
    
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
