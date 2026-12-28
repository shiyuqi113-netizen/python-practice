from pathlib import Path
from organizer.rules import category_for
from datetime import datetime

def plan_by_extension(folder):
    """返回 [(源路径, 目标路径), ...]；只处理文件，目录跳过。"""
    folder = Path(folder)
    plan = []
    for p in sorted(folder.iterdir()):
        if p.is_file():
            category = category_for(p.name)
            dest = folder / category / p.name
            plan.append((p,dest))
    return plan

def plan_by_date(folder):
    folder = Path(folder)
    plan = []
    for p in sorted(folder.iterdir()):
        if p.is_file():
            month = datetime.fromtimestamp(p.stat().st_mtime).strftime("%Y-%m")
            plan.append((p,folder / month / p.name))
    return plan