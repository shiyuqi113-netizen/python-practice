# 第 5 周 · 算法 349：两个数组的交集
#
# 题目
#   给两个整数数组 nums1、nums2，返回它们的交集（结果里的每个元素只出现一次，顺序随意）。
#
# 示例
#   [1,2,2,1] 和 [2,2]         → [2]
#   [4,9,5]   和 [9,4,9,8,4]   → [4, 9]（或 [9, 4]）
#
# 两种写法，都写一遍：
#   A：用 set。set(nums1) & set(nums2)
#   B：用 dict 计数（如果要求「重复次数也取最小」就得用这个——像 350 那题）
#
# 提示（卡 20 分钟再看）
#   · A：result = set(nums1) & set(nums2); print(list(result))
#   · B：counts 数 nums1 → 遍历 nums2 的 set
#
# 验收：2 组示例全过。

# ↓↓↓ 从这里开始写 ↓↓↓
nums1 = [1, 2, 2, 1]
nums2 = [2, 2]
#方法A
def intersectionA(nums1,nums2):
    s1 = set(nums1)
    s2 = set(nums2)
    return list(s1 & s2)
#方法B
def intersectionB(nums1,nums2):
    num_dict = {}
    result = []
    for num in nums1:
        num_dict[num] = True
    seen = set()
    for num in nums2:
        if num in num_dict and num not in seen:
            result.append(num)
            seen.add(num)
    return result

print(intersectionA(nums1,nums2))
print(intersectionB(nums1,nums2))
    

