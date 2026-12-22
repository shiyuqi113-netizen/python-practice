# 第 3 周 · 算法 350：两个数组的交集 II
#
# 题目
#   给两个整数列表 nums1、nums2，返回它们的交集。
#   每个元素在结果里出现的次数 = 它在两个数组里出现次数的最小值。顺序随意。
#
# 示例
#   [1, 2, 2, 1] 和 [2, 2]        → [2, 2]
#   [4, 9, 5]     和 [9, 4, 9, 8, 4] → [9, 4]（或 [4, 9]）
#   [1, 2, 3]     和 [4, 5, 6]     → []
#
# 考点：dict 计数 + 消耗式匹配
#   1. 先用 dict 数清楚 nums1 里每个数出现几次
#   2. 再遍历 nums2：如果 counts 里这个数还有剩余（> 0），就收进结果列表，并把计数减 1
#      —— 这一步叫"消耗"，保证不会多算
#
# 要求
#   1. 不要用 collections.Counter（等于是让别人替你写）。自己用 dict 计数。
#   2. 写成一个函数 intersect(nums1, nums2)，返回结果列表。
#
# 提示（卡 20 分钟再看）
#   · counts[n] = counts.get(n, 0) + 1
#   · if counts.get(n, 0) > 0: result.append(n); counts[n] -= 1
#   · 别忘了 counts[n] -= 1 挪到 if 里面，不然会死循环（其实不会，但逻辑就错了）
#
# 验收：3 组示例全过。

# ↓↓↓ 从这里开始写 ↓↓↓
nums1 = [4, 9, 5]
nums2 = [9, 4, 9, 8, 4]
def intersect(nums1, nums2):
    set1={}
    for item in nums1:
        set1[item] = set1.get(item, 0) + 1
    result = []
    for item in nums2:
        if set1.get(item, 0) > 0:
            result.append(item)
            set1[item] -= 1
    return result
print(intersect(nums1, nums2))