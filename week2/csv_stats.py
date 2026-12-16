# 第 2 周 · 文件练习：读 CSV 算统计
#
# 目标：把「文件 → 数据 → 结论 → 写回文件」这条链路走通。
# 数据：data/scores.csv（两列 name, score，8 行）
#
# 要输出到 data/report.txt 的内容（顺序照抄）
#   人数: 8
#   平均分: 80.1
#   最高分: 钱七 100
#   及格率: 87.5%
#
# 要求
#   1. 用 csv 模块的 DictReader 读，每一行自动变成一个 dict：
#        {"name": "张三", "score": "78"}
#      ⚠️ CSV 读出来的值全是字符串，score 要自己 int() 转。
#   2. 算人数、平均分（1 位小数）、最高分的人、及格率（1 位小数 %）。
#   3. 用 "w" 把上面的四行写进 data/report.txt（每行末尾要有 \n）。
#   4. 写完重新打开 data/report.txt 打印出来，验证内容确实写进去了。
#
# 提示（卡 20 分钟再看）
#   import csv
#   with open("data/scores.csv", encoding="utf-8", newline="") as f:
#       for row in csv.DictReader(f):
#           ...      # row 是 dict
#   newline="" 是 csv 模块文档要求这么写的（不然 Windows 上会多出空行）。
#   写 report 的时候把四行拼成一个字符串再一次性 write，比 write 四次干净。
#
# 验证清单
#   · 人数是 8
#   · 平均分 80.1
#   · 最高分是「钱七 100」
#   · 及格率 87.5%
#   · data/report.txt 打开看，四行，没有多余空行

# ↓↓↓ 从这里开始写 ↓↓↓
import csv
students = []
with open("data/scores.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        students.append({"name": row["name"], "score": int(row["score"])})
count = len(students)
average = round(sum(student["score"] for student in students) / count, 1)
max_item = max(students, key=lambda x: x["score"])
max_name = max_item["name"]
max_score = max_item["score"]
pass_num = sum(1 for student in students if student["score"] >= 60)
pass_rate = round(pass_num / count * 100, 1)
report = (
    f"人数: {count}\n"
    f"平均分: {average}\n"
    f"最高分: {max_name} {max_score}\n"
    f"及格率: {pass_rate}%\n"
)
with open("data/report.txt", "w", encoding="utf-8") as f:
    f.write(report)
with open("data/report.txt", encoding="utf-8") as f:
    print(f.read())