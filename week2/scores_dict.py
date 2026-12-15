# 第 2 周 · 用 dict 重写成绩统计
#
# 同样的六项输出，换一套数据结构。这是本周最重要的一题。
#
# 数据（比 list 版多了一条「谁」的信息）
#   scores = {"张三": 78, "李四": 92, "王五": 65, "赵六": 88,
#             "钱七": 100, "孙八": 55, "周九": 71, "吴十": 92}
#
# 要输出七件事
#   1. 人数
#   2. 平均分（1 位小数）
#   3. 最高分的人、最低分的人 —— 要带名字！
#        最高分：钱七 100
#        最低分：孙八 55
#   4. 按分数从高到低打印全部人，每人一行：
#        吴十: 92
#        李四: 92
#        ...
#   5. 及格人数（>= 60）与及格率（1 位小数，百分比）
#   6. 高于平均分的人名（用 list 收集，再打印）
#   7. 每人一行「姓名 分数 等级」，等级规则：
#        优秀 >= 90 ／ 良好 80~89 ／ 及格 60~79 ／ 不及格 < 60
#
# 要求
#   1. 第 3 项不许用 max(scores.values()) —— 那样只知道"最高 100"，不知道是谁。
#      用 for name, score in scores.items() 遍历，自己记录"当前最高分和它的人"。
#      （这才是 dict 比 list 强的地方，也是这题的意义。）
#   2. 第 4 项的排序提示（先照抄这个形状，第 3 周正式学 lambda）：
#        for name, score in sorted(scores.items(), key=lambda x: x[1], reverse=True):
#      key= 表示「按什么排」，x 是 (名字, 分数) 这个整体，x[1] 就是分数；
#      reverse=True 表示从大到小。
#   3. 第 6 项用 list 收集，第 7 项用 if/elif/elif/else 链。
#   4. 全程用 dict 的遍历，不许为了排顺序把数据转回 list 版的写法。
#
# ═══ 一个必须回答的问题（写在文件末尾注释里）═══
#   昨天那个 list 版，能不能回答「谁最高分」？为什么不能？
#   换成 dict 之后为什么就能了？用一句话说清。
#
# 提示（卡 20 分钟再看）
#   · 找最高分的人：
#       top_name = None; top_score = -1
#       for name, score in scores.items():
#           if score > top_score:  top_score = score; top_name = name
#   · 第 6 项和上一题一样：先算 avg 存变量，再遍历比较，用 list.append 收集名字。
#   · 第 7 项：先在循环里判断出等级字符串，再 print。

# ↓↓↓ 从这里开始写 ↓↓↓
scores = {"张三": 78, "李四": 92, "王五": 65, "赵六": 88,
          "钱七": 100, "孙八": 55, "周九": 71, "吴十": 92}
#任务一
all_people = len(scores)
print(f"人数: {all_people}")
#任务二
avg_score = sum(scores.values()) / all_people
print(f"平均分: {avg_score:.1f}")
#任务三
max_name = None
max_score = -1
min_name = None
min_score = 101
for name, score in scores.items():
    if score > max_score:
        max_score = score
        max_name = name
    if score < min_score:
        min_score = score
        min_name = name
print(f"最高分的人: {max_name} {max_score}")
print(f"最低分的人: {min_name} {min_score}")
#任务四
for name,score in sorted(scores.items(), key=lambda x: x[1], reverse=True):
    print(f"{name}: {score}")
#任务五
pass_people = 0
for score in scores.values():
    if score >= 60:
        pass_people += 1
pass_rate = pass_people / all_people * 100
print(f"及格人数:{pass_people} 及格率:{pass_rate:.1f}%")
#任务六
above_avg = []
for name, score in scores.items():
    if score > avg_score:
        above_avg.append(name)
print(f"高于平均分的人名: {above_avg}")
#任务七
for name, score in scores.items():
    if score >= 90:
        level = "优秀"
    elif score >= 80:
        level = "良好"
    elif score >= 60:
        level = "及格"
    else:
        level = "不及格"
    print(f"{name} {score} {level}")
#   昨天那个 list 版，能不能回答「谁最高分」？为什么不能？
#   换成 dict 之后为什么就能了？用一句话说清。
#   因为 list 只能通过索引访问元素，而 dict 可以通过键直接访问对应的值，从而能够同时获取姓名和分数信息。
#   list 要你自己维护姓名和分数的配对（靠下标对齐，增删一个要改两处）；dict 把“名字 → 分数”的绑定写进了结构本身，键就是身份，改一个地方就行。