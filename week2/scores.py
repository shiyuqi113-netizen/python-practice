# 第 2 周 · 综合练习：成绩统计
#
# 数据（写死在开头，不用输入）
#   scores = [78, 92, 65, 88, 92, 71, 100, 55]
#
# 要输出六件事
#   1. 人数
#   2. 平均分（保留 1 位小数）
#   3. 最高分、最低分
#   4. 排序后的成绩（升序）
#   5. 及格人数（>= 60）与及格率（保留 1 位小数，写百分比）
#   6. 高于平均分的人数
#
# 输出示例（数字自己算，格式照这个来）
#   人数：8
#   平均分：77.6
#   最高分：100，最低分：55
#   排序后：[55, 65, 71, 78, 88, 92, 92, 100]
#   及格：7 人，及格率：87.5%
#   高于平均分：4 人
#
# 要求
#   1. 第 1、3 项用内置函数 len() / max() / min()，第 2 项用 sum()。
#      （昨天你把 sum 遮蔽成了 10，今天把它用回来 —— 它是内置函数，不用先定义。）
#   2. 第 5、6 项用 for 循环 + 计数器，不许手算。
#   3. 排序要保留原列表不变？还是原地排序？**自己决定，并在注释里写明为什么。**
#      （提示：第 5、6 项如果先排序再统计，结果会不一样吗？想清楚顺序。）
#
# 提示（卡 20 分钟再看）
#   · 平均分 = sum(scores) / len(scores)
#   · 及格率 = 及格人数 / 人数 * 100
#   · 第 6 项要先算出平均分存进变量，再遍历比较 —— 不能用两次 sum/len 现场算，
#     虽然结果一样，但"先算好再用"是可读性。
#   · 计数器：count = 0 然后每次满足条件就 count += 1

# ↓↓↓ 从这里开始写 ↓↓↓
scores = [78, 92, 65, 88, 92, 71, 100, 55]
all_people = len(scores)
print(f"人数：{all_people}")
avg = sum(scores) / all_people
print(f"平均分：{avg:.1f}")
max_score = max(scores)
min_score = min(scores)
print(f"最高分：{max_score}，最低分：{min_score}")
sorted_scores = sorted(scores)  # 保留原列表不变，因为后续统计需要
print(f"排序后：{sorted_scores}")
pass_people = 0
for score in scores:
    if score >= 60:
        pass_people += 1
pass_rate = pass_people / all_people * 100
print(f"及格：{pass_people} 人，及格率：{pass_rate:.1f}%")
above_avg_people = 0
for score in scores:
    if score > avg:
        above_avg_people += 1
print(f"高于平均分：{above_avg_people} 人")