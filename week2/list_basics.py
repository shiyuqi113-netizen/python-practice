# 第 2 周 · 第 1 课：列表 list
#
# 目标：会用列表存一组数、按位置取、增删、排序、遍历。
# 规矩：下面每个任务都自己写，写完跑一遍看输出，别只看不写。
#
# ═══ 概念（读完就动手，不要往后翻）═══════════════
#
# 列表 = 一串有顺序的值，用方括号，逗号分隔。
#   nums = [3, 1, 4, 1, 5]
#   names = ["张三", "李四"]
#   mixed = [1, "two", 3.0, True]      # 什么类型都能放，但别这么干
#
# 取：下标从 0 开始，负数从后往前
#   nums[0]  → 3      nums[-1] → 5
#
# 切：nums[a:b] 取 a 到 b（不含 b）
#   nums[0:3] → [3, 1, 4]      nums[:2] → [3, 1]      nums[2:] → [4, 1, 5]
#   nums[::-1] → [5, 1, 4, 1, 3]   # 反转
#
# 长：len(nums) → 5
#
# 增删（注意：这些都会改变原列表）
#   nums.append(9)      # 末尾追加一个
#   nums.insert(0, 9)   # 在下标 0 处插入 9，原来的挤到后面
#   nums.remove(1)      # 删掉第一个值为 1 的元素
#   nums.pop()          # 删掉并返回最后一个
#   nums.pop(0)         # 删掉并返回下标 0 的
#
# 排序
#   nums.sort()              # 原地排序，nums 本身变了，返回 None
#   sorted(nums)             # 返回一个排好序的新列表，nums 不变
#   nums.sort(reverse=True)  # 从大到小
#
# 查
#   1 in nums        → True / False
#   nums.index(4)    → 4 第一次出现的下标
#
# ═══ 跟着写 6 个任务 ═══════════════════════════
#
# 任务 1：建一个列表 [3, 1, 4, 1, 5, 9, 2, 6]，打印第 1 个元素和最后 1 个元素。
#
# 任务 2：用切片打印「中间四个元素」（下标 2 到 5）。
#
# 任务 3：用切片打印这个列表的反转。
#
# 任务 4：往列表末尾追加 8，再删掉第一个 1，打印列表和它的长度。
#         （提示：先 append，再 remove。想清楚 remove(1) 删的是哪一个。）
#
# 任务 5：把列表排序，打印排序后的结果；再打印"最小值"和"最大值"。
#         （提示：排序后 nums[0] 和 nums[-1] 就是最小值和最大值。）
#
# 任务 6（进阶）：用 for 循环遍历列表，打印每个元素和它的下标，格式：
#         [0] 1
#         [1] 2
#         ...
#         提示：for i in range(len(nums)) 然后 nums[i]；
#              或者试试更 Python 的写法：for i, n in enumerate(nums)

# ↓↓↓ 从这里开始写 ↓↓↓
nums = [3, 1, 4, 1, 5, 9, 2, 6]
# 任务 1
print(nums[0],nums[-1])
# 任务 2
print(nums[2:6])
# 任务 3
print(nums[::-1])
# 任务 4
nums.append(8)
nums.remove(1)
print(nums,len(nums))
# 任务 5
nums.sort()
print(nums)
print(nums[0],nums[-1])
# 任务 6
for i in range(len(nums)):
    print(f"[{i}] {nums[i]}")
for i, n in enumerate(nums):
    print(f"[{i}] {n}")
a = [3, 1, 4]
b = a #b = a 不复制列表，只是给同一个列表起了第二个名字。改 b 就是改 a。
b.append(9)
print(a)
# b = a          # ❌ 这不是复制，是起别名：a 和 b 指向同一块内存
# b = a.copy()   # ✅ 真复制，之后改 b 不影响 a
# b = a[:]       # ✅ 另一种复制（切片本身就是新建列表）