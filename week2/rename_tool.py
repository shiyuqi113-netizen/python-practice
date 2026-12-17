# 第 2 周验收 · 批量重命名工具
#
# 这是你第一个「会改硬盘上文件」的程序。真实工具的第一课：
#   先看它要干什么（预览），再让它干。
#
# 数据：同目录下的 rename_demo/ 文件夹（10 个文件 + 1 个子目录）
#
# 目标
#   把 rename_demo 里的文件统一改名：vacation_001.jpg、vacation_002.jpg ……
#     · 编号从 1 开始，3 位补零
#     · 保留原扩展名（noext 这种没有扩展名的，扩展名就是空）
#     · 只处理文件；子目录必须跳过，不进去、不报错
#
# 规则
#   1. 脚本顶部写 DRY_RUN = True。为 True 时只打印不动文件；False 时才真的改。
#   2. 先 DRY_RUN=True 演练一遍，确认输出对，再改 False 跑真的。
#   3. 目标文件名已存在时不覆盖 —— 打印「跳过（目标已存在）」并计数。
#   4. 排序按原文件名字符串排（Python 默认顺序）。注意「照片10」会排在「照片2」前面，
#      这是题目规定的，不是 bug。
#   5. 最后打印：成功 N 个，跳过 M 个。
#   6. 真改的时候，把每条「旧名 -> 新名」追加写进同目录的 rename_log.txt，
#      以后出问题能照着改回来。
#   7. 跑完检查：文件数没变，子目录还在、内容没动。
#
# 验收
#   1. DRY_RUN=True：打印 10 条「将重命名」，rename_demo 里一个文件都没变
#   2. DRY_RUN=False：rename_demo 里变成 vacation_001 ~ vacation_010，扩展名对应正确
#   3. 再跑一次：不报错，10 条全部跳过（目标已存在）
#   4. 子目录原封不动
#
# 提示（卡 25 分钟再看）
#   · 遍历文件夹：folder.iterdir()
#   · 只要文件并排序：sorted([p for p in folder.iterdir() if p.is_file()])
#   · 扩展名：p.suffix
#   · 新路径：folder / new_name
#   · 改名：p.rename(新路径)
#   · 判目标存在：(folder / new_name).exists()
#   · 补零：f"{i:03d}"
#   · 不要在文件改名过程中修改正在遍历的列表 —— 先把要处理的文件收集成列表再循环。

# ↓↓↓ 从这里开始写 ↓↓↓
from pathlib import Path
DRY_RUN = False  # True 只打印不动文件；False 才真的改
folder = Path(__file__).parent / "rename_demo"
names = sorted([p.name for p in folder.iterdir() if p.is_file()])
success_count = 0
skip_count = 0
for i, old_name in enumerate(names, start=1):
    old_path = folder / old_name
    new_name = f"vacation_{i:03d}{old_path.suffix}"
    new_path = folder / new_name
    if new_path.exists():
        print(f"跳过（目标已存在）：{old_name} -> {new_name}")
        skip_count += 1
        continue
    if DRY_RUN:
        print(f"将重命名：{old_name} -> {new_name}")
    else:
        old_path.rename(new_path)
        with open(folder.parent / "rename_log.txt", "a", encoding="utf-8") as log_file:
            log_file.write(f"{old_name} -> {new_name}\n")
        print(f"已重命名：{old_name} -> {new_name}")
    success_count += 1
print(f"成功 {success_count} 个，跳过 {skip_count} 个。")

