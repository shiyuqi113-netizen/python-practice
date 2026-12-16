# 第 2 周 · 第 5 课：异常处理（try / except）
#
# 目标：让程序遇到坏输入、坏文件、坏数据时「不崩，给你一个交代」。
# 这是第 2 周的收尾课，也是你之后所有脚本的地基——没人会用一个一遇坏数据就死的工具。
#
# ═══ 概念 ═══════════════════════════════════════
#
# 基本形状
#   try:
#       score = int(input("请输入分数："))      # 可能出错的只有这一行
#   except ValueError as e:
#       print("输入的不是数字：", e)            # 出错了，走这里
#   else:
#       print("没出错，走这里")                 # 可选，没出错时执行
#   finally:
#       print("不管对错，最后都走这里")          # 可选
#
# 常见异常类型（要认得，不要背）
#   ValueError            float("abc") / int("abc")
#   TypeError             "1" + 1
#   KeyError              d["不存在的键"]
#   IndexError            lst[999]
#   ZeroDivisionError     1 / 0
#   FileNotFoundError     open("不存在的文件")
#
# 两个原则（比语法重要）
#   1. 只捕获你知道怎么处理的异常类型。写 `except:` 或 `except Exception:` 会把
#      所有错都吞掉——包括你自己写错的 NameError。程序不崩了，但结果错了，更难查。
#   2. try 的范围要小。把三行无关代码包进去，出错时你不知道是哪一行。
#
# ═══ 4 个任务 ══════════════════════════════════
#
# 任务 1：写一个"直到输入合法数字才继续"的程序：
#         提示输入年龄，如果输入的不是整数，就提示"请输入整数"并重新问，
#         直到输入合法为止。提示：while True + try/except + break。
#
# 任务 2：安全除法。输入两个数，输出 a / b。
#         如果 b 是 0，提示"除数不能为 0"，不要崩。
#         要求：先想清楚——这个能用 if 判断，为什么还要用 try？（注释里写答案）
#
# 任务 3：试着打开一个不存在的文件 data/not_exist.txt，
#         捕获 FileNotFoundError，打印「文件不存在：xxx」，程序继续往下走。
#         最后再 print 一句「程序没崩」——证明异常被拦住了。
#
# 任务 4（重点，数据清洗的原型）：
#         读 data/scores_bad.csv，里面有一行 score 是 "abc"（转 int 会失败）。
#         要求：**遇到坏行跳过并计数，不许崩**，最后打印：
#           有效行数: 4
#           跳过行数: 1
#         提示：try/except 只包住 int(row["score"]) 这一行；
#               正常行 append 到列表，坏行 bad += 1；
#               最后还想看看有效分数平均分的话，多打一行也行。
#
# 验收：任务 1 输入 abc 后再输入 18，应该重问一次然后继续；
#       任务 2 输入 10 和 0，要给出提示而不是 traceback；
#       任务 4 必须打印「有效行数: 4 / 跳过行数: 1」。

# ↓↓↓ 从这里开始写 ↓↓↓
#任务一
while True:
    try:
        age = int(input("请输入年龄："))
        break
    except ValueError:
        print("请输入整数")
#任务二
a = int(input("请输入被除数："))
b = int(input("请输入除数："))
try:
    result = a / b
    print("结果是：", result)
except ZeroDivisionError:
    print("除数不能为 0")
#任务三
try:
    with open("data/not_exist.txt", encoding="utf-8") as f:
        content = f.read()
except FileNotFoundError as e:
    print("文件不存在：", e)
finally:
    print("程序没崩")
#任务四
import csv
with open("data/scores_bad.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    valid_count = 0
    bad_count = 0
    scores = []
    for row in reader:
        if not row["name"].strip():  
            bad_count += 1
            continue
        try:
            score = int(row["score"])
            scores.append(score)
            valid_count += 1
        except ValueError:
            bad_count += 1
print("有效行数:", valid_count)
print("跳过行数:", bad_count)
print("平均分:", sum(scores) / valid_count if valid_count > 0 else 0)
