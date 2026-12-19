# 周末综合小工具：扩展名统计
#
# 第 2 周的"结业题"——没有新语法，全是这周学过的东西拼起来：
#   Path 遍历、dict 计数、排序、字符串处理、异常。
#
# 需求
#   统计 data/ 文件夹里每种扩展名各有多少个文件，按数量从多到少打印。
#
# 对当前的 data/，输出应该正好是：
#   .txt  4
#   .csv  2
#   总文件数: 6
#
# 规则
#   1. 只统计文件，子目录跳过（data/ 现在没有子目录，但代码要写对）。
#   2. 用 dict 计数：counts[suffix] = counts.get(suffix, 0) + 1
#   3. 没有扩展名的文件（比如 noext）统计到 "(无扩展名)" 这个键下。
#   4. 按数量从多到少排；数量相同时按扩展名字母序。
#   5. 打印格式：扩展名 + 两个空格 + 数量。
#
# 提示（卡 20 分钟再看）
#   · folder = Path(__file__).parent / "data"
#   · p.suffix 对 noext 返回 ""
#   · dict 排序可以先 sorted(counts.items(), key=...)：
#        key=lambda kv: (-kv[1], kv[0])
#      -kv[1] 表示数量倒序，kv[0] 表示数量相同时按扩展名升序。
#   · 写 is_file() 判断不是"多此一举"——数据目录里以后多了子目录，你的代码应该还活着。
#
# 验收
#   · 对 data/ 跑出 .txt 4 / .csv 2 / 总文件数 6
#   · 把 data 换成 week2（顶层有 11 个 .py + 1 个 rename_log.txt、几个目录），
#     输出里 .py 的数量应该对得上，目录不参与统计。

# ↓↓↓ 从这里开始写 ↓↓↓
from pathlib import Path
folder = Path(__file__).parent / "data"
counts = {}
for p in folder.iterdir():
    if p.is_file():
        suffix = p.suffix or "(无扩展名)"
        counts[suffix] = counts.get(suffix, 0) + 1
# 打印结果
for suffix, count in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
    print(f"{suffix}  {count}")
print(f"总文件数: {sum(counts.values())}")

