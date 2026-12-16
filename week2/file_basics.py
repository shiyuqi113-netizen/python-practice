# 第 2 周 · 第 4 课：文件读写
#
# 目标：能读一个文本文件、能写一个新文件。这是第 2 周最后一个新东西。
# 数据文件已经放好：data/notes.txt
#
# ═══ 概念 ═══════════════════════════════════════
#
# 读文件
#   with open("data/notes.txt", encoding="utf-8") as f:
#       text = f.read()          # 整个文件变成一个字符串
#       lines = f.readlines()    # 一段一行，返回列表（每行末尾带 \n）
#
# 逐行读（文件大时用这个，省内存）
#   with open("data/notes.txt", encoding="utf-8") as f:
#       for line in f:
#           ...                  # line 是字符串，末尾带 \n
#
# 写文件
#   with open("data/out.txt", "w", encoding="utf-8") as f:
#       f.write("第一行\n")
#     "w" = 覆盖：文件不存在就新建，存在就清空重写
#     "a" = 追加：写到文件末尾
#
# 为什么必须写 encoding="utf-8"
#   不写的话，Windows 默认按 GBK 解码，中文会乱码、或者直接抛 UnicodeDecodeError。
#   以后所有 open() 都带上它，别省。
#
# with 是干什么的
#   保证文件用完自动关闭——即使中间报错也会关。不用 with 就得自己 f.close()，
#   忘了就是文件句柄泄漏。
#
# 路径
#   from pathlib import Path
#   p = Path("data/notes.txt")
#   p.exists()          # True / False
#   p.name              # "notes.txt"
#   p.parent            # "data"
#   p.stat().st_size    # 文件大小，单位字节
#
# ═══ 6 个任务 ══════════════════════════════════
#
# 任务 1：打开 data/notes.txt，用 read() 读出全部内容，打印前 3 行。
#         提示：text.splitlines() 变成列表，再取 [:3]
#
# 任务 2：统计并打印：总行数、总字符数（含换行）、非空行数。
#         提示：总行数 = len(lines)；字符数 = len(text)
#         非空行：for line in lines: if line.strip(): ...
#
# 任务 3：逐行读（for line in f:），打印带行号的内容，行号从 1 开始，去掉行末的 \n：
#         1  Python 学习笔记 · 第 1 周
#         2  2026-12-10 晴
#         提示：line.rstrip("\n") 或 line.strip()
#
# 任务 4：新建 data/output.txt，写入三行：
#         line one
#         line two
#         line three
#         用 "w" 模式。写完重新打开读出来打印，验证真的写进去了。
#
# 任务 5：用 "a" 模式往 data/output.txt 追加一行 "line four"，再读出来确认有 4 行。
#
# 任务 6：用 pathlib 检查 data/output.txt 是否存在，存在就打印文件名和文件大小（字节）。
#
# 两个坑（一定会碰到）
#   · 相对路径以「你运行命令时所在的目录」为准。在 week2 目录下运行才对：
#       cd D:\学习看板\python-practice\week2
#       ..\..\.venv\Scripts\python.exe file_basics.py
#     在别的目录运行会 FileNotFoundError。
#   · "w" 会清空文件——别拿它对着 notes.txt 试。

# ↓↓↓ 从这里开始写 ↓↓↓
from pathlib import Path
# 任务一
with open("data/notes.txt", encoding="utf-8") as f:
    text = f.read()
    lines = text.splitlines()
    print("\n".join(lines[:3]))
# 任务二
print("总行数:", len(lines))
print("总字符数:", len(text))
non_empty_lines = sum(1 for line in lines if line.strip())
print("非空行数:", non_empty_lines)
# 任务三
with open("data/notes.txt", encoding="utf-8") as f:
    for i, line in enumerate(f, start=1):
        print(f"{i}  {line.rstrip()}")
# 任务四
with open("data/output.txt", "w", encoding="utf-8") as f:
    f.write("line one\n")
    f.write("line two\n")
    f.write("line three\n")
with open("data/output.txt", encoding="utf-8") as f:
    print(f.read())
# 任务五
with open("data/output.txt", "a", encoding="utf-8") as f:
    f.write("line four\n")
with open("data/output.txt", encoding="utf-8") as f:
    print(f.read())
# 任务六
p = Path("data/output.txt")
if p.exists():
    print("文件名:", p.name)
    print("文件大小:", p.stat().st_size, "字节")  

