from pathlib import Path
from organizer.rules import category_for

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
