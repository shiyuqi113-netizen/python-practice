# 第 2 周 · 第 3 课：字典 dict
#
# 为什么 dict 是这一周的主角：
#   以后你写的所有 AI 相关代码，数据几乎都是字典——模型返回的是 dict、配置文件是 dict、
#   评测结果是 dict、JSON 就是"长得像 dict 的字符串"。这一课不熟，后面寸步难行。
#
# ═══ 概念 ═══════════════════════════════════════
#
# 字典 = 一堆「键 → 值」的对照表，用花括号。
#   scores = {"张三": 78, "李四": 92, "王五": 65}
#
# 取：用键查值（不是用下标！）
#   scores["张三"]        → 78
#   scores["赵六"]        → KeyError 报错！这是 dict 最容易踩的坑
#   scores.get("赵六")    → None，不报错
#   scores.get("赵六", 0) → 0，给个默认值
#
# 增 / 改（写法一样，键存在就是改，不存在就是加）
#   scores["赵六"] = 71
#   scores["张三"] = 88
#
# 删
#   del scores["赵六"]
#
# 查
#   "张三" in scores      → True
#   len(scores)           → 有几个键
#
# 遍历（三种，都要会）
#   for name in scores:                      # 只有键
#   for score in scores.values():            # 只有值
#   for name, score in scores.items():       # 键和值都有 ← 最常用
#
# 一个限制：键必须唯一，且必须是不可变类型（字符串、数字、元组可以；列表不行）。
#
# ═══ 6 个任务 ══════════════════════════════════
#
# 任务 1：建一个三人成绩字典（自己编数据，中文名），打印其中一人的分数。
#
# 任务 2：新增第四人，把第一人的分数改掉，打印整个字典（直接 print(scores) 看结构）。
#
# 任务 3：用 in 判断某人是否在字典里，在就打印分数，不在就打印"查无此人"。
#
# 任务 4：先用 [] 取一个不存在的键，看报什么错（抄下来）；
#        再改用 get() 取同一个键，对比结果。两段都写进文件里。
#
# 任务 5：遍历字典，打印成这种格式：
#         张三: 78
#         李四: 92
#
# 任务 6：算全班平均分。提示：sum(scores.values()) / len(scores)
#
# ═══ 想清楚再写（写在注释里）════════════════════
#   · dict 和 list 最大的区别是什么？（提示：怎么找到想要的那一个）

# ↓↓↓ 从这里开始写 ↓↓↓
scores = {"张三": 78, "李四": 92, "王五": 65}
#任务一
print(scores["张三"])  
#任务二
scores["赵六"] = 71
scores["张三"] = 88
print(scores)
#任务三
name = "李四"
if name in scores:
    print(scores[name])
else:
    print("查无此人")
#任务四
try:
    print(scores["小明"])
except KeyError as e:
    print(f"KeyError: {e}")
print(scores.get("小明"))
#任务五
for name, score in scores.items():
    print(f"{name}: {score}")
#任务六
average_score = sum(scores.values()) / len(scores)
print(f"全班平均分: {average_score}")
#dict 和 list 最大的区别是什么？你为什么会在某个场景选 dict 而不是 list？
#dict 通过键来访问值，而 list 通过索引来访问元素。在需要根据唯一标识符快速查找数据的场景下，dict 更加高效和直观。