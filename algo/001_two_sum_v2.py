# 第 1 周 · 算法题 001 进阶：两数之和 · 找出所有配对
#
# 上一版找到一个就打印、就结束。这一版要把所有配对都找出来，最后统一打印。
#
# 需求
#   给定 nums 和 target，找出「所有」满足 nums[i] + nums[j] == target 的下标对（i < j）。
#   先全部收集到一个列表里，最后一次性打印；一对都没有时打印「没有符合条件的配对」。
#
# 示例
#   nums = [1, 2, 3, 4, 5], target = 6
#     → [0, 4]     （1 + 5）
#     → [1, 3]     （2 + 4）
#   共 2 对
#
#   nums = [2, 7, 11, 15], target = 18
#     → [1, 2]     （7 + 11）
#
#   nums = [1, 2, 3], target = 100
#     → 没有符合条件的配对
#
# 硬要求（这条是重点）
#   **不许边算边 print。** 必须先用列表把结果收集起来，循环结束后再统一打印。
#   这是"先算完、再输出"的思维顺序，后面处理数据时天天用。
#
# 你需要的新语法（列表的三个操作）
#   result = []              # 建一个空列表
#   result.append([i, j])    # 往列表末尾塞一个元素（这里塞的是一对下标，本身也是列表）
#   len(result)              # 列表里有几个元素
#   if not result:           # 空列表判断（空列表当条件时是 False）
#
# 打印建议
#   for pair in result:
#       print(pair)
#
# ↓↓↓ 从这里开始写 ↓↓↓
nums = [1, 2, 3, 4, 5]
target = 6
result = [] # 建一个空列表
for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        if nums[i]+nums[j] == target:
            result.append([i, j]) # 往列表末尾塞一个元素
if not result: # 空列表判断
    print("没有符合条件的配对")
else:
    for pair in result:
        print(pair)

