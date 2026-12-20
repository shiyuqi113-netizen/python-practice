# 第 3 周 · 文件处理重做（复盘中那个卡点的专项）
#
# 规矩：**不许打开 week2/file_basics.py**，也不许翻 week2 里你写过的旧脚本。
# 可以查 Python 文档，可以查我给的提示。卡住超过 15 分钟再看提示。
#
# 数据：week2/data/notes.txt
# 输出：week2/data/redo_out.txt（新建）
#
# 任务（和当初 file_basics 的任务 1–5 一样，但是全新写的）
#   1. 读 notes.txt 全部内容，打印前 3 行
#   2. 打印：总行数、总字符数（含换行）、非空行数
#   3. 逐行打印带行号（从 1 开始，去掉行尾换行）：1  Python 学习笔记 · 第 1 周
#   4. 新建 week2/data/redo_out.txt，写入三行：line one / line two / line three
#   5. 用 "a" 追加 line four，再读出来确认有 4 行
#
# 提示（卡 15 分钟再看）
#   · 这个文件在 week3/ 里，数据在 week2/data/：
#       Path(__file__).parent.parent / "week2" / "data" / "notes.txt"
#   · 读：with open(路径, encoding="utf-8") as f: ……
#   · 逐行读：for line in f: ……
#   · 写：open(路径, "a", encoding="utf-8") 的 "a" 是追加
#   · 记得 encoding="utf-8"，别省。
#
# 判定：写出来能跑出正确结果，才算把"知道 API、但串不起来"这个卡点解决。
# 写完了自己跑一遍，把输出留着对比。

# ↓↓↓ 从这里开始写 ↓↓↓
from pathlib import Path
with open(Path(__file__).parent.parent/"week2"/"data"/"notes.txt", encoding="utf-8") as f:
    lines=f.readlines()
    print(lines[:3])
    total_lines=len(lines)
    total_chars=sum(len(line) for line in lines)
    non_empty_lines=sum(1 for line in lines if line.strip())
    print(f"总行数: {total_lines}, 总字符数: {total_chars}, 非空行数: {non_empty_lines}")
with open(Path(__file__).parent.parent/"week2"/"data"/"notes.txt",  encoding="utf-8") as f:
    for i,line in enumerate(f, start=1):
        print(f"{i}  {line.rstrip()}")
with open(Path(__file__).parent.parent/"week2"/"data"/"redo_out.txt", "w", encoding="utf-8") as f:
    f.write("line one\nline two\nline three\n")
with open(Path(__file__).parent.parent/"week2"/"data"/"redo_out.txt", "a", encoding="utf-8") as f:
    f.write("line four\n")
with open(Path(__file__).parent.parent/"week2"/"data"/"redo_out.txt", encoding="utf-8") as f:
    print(f.readlines())
