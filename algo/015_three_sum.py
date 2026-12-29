# 第 6 周 · 算法 15：三数之和
#
# 题目
#   给一个整数数组 nums，找出所有和为 0 的不重复三元组（i < j < k）。
#   打印每个三元组。
#
# 示例
#   [-1, 0, 1, 2, -1, -4]  → [-1, -1, 2] 和 [-1, 0, 1]
#   [0, 0, 0]              → [0, 0, 0]
#   [1, 2, -2, -1]         → 空（没有和为 0 的三元组）
#
# 这是第一道「中等」题，也是双指针第一次真正发挥作用：固定一个数，剩下的用双指针。
#
# 思路（想 20 分钟再看）
#   1. 先排序（双指针必须有序）
#   2. for i in range(len(nums) - 2):  固定 nums[i]
#         l = i + 1, r = len(nums) - 1
#         while l < r:
#             s = nums[i] + nums[l] + nums[r]
#             s == 0 → 记录 [nums[i], nums[l], nums[r]]，然后 l += 1, r -= 1
#             s < 0  → l += 1（和太小，左指针右移）
#             s > 0  → r -= 1（和太大，右指针左移）
#   3. 去重：nums[i] 和上一个相同就跳过；三元组里 l / r 移动后遇到相同值也要跳过
#      （否则会出重复答案）
#
# 提示（卡 25 分钟再看）
#   · 先写「不去重」的版本，跑通 [-1,0,1,2,-1,-4]（会得到重复的 [-1,0,1]），再加去重
#   · 排序后 nums[i] > 0 就可以 break（后面不可能和为 0）
#   · 去重逻辑：
#       if i > 0 and nums[i] == nums[i-1]: continue
#       找到一组后：while l < r and nums[l] == nums[l+1]: l += 1
#   · 这题考的是「双指针 + 去重」，不是公式
#
# 验收：3 组示例全过。

# ↓↓↓ 从这里开始写 ↓↓↓
nums = [-1, 0, 1, 2, -1, -4]
def threeSum(nums):
    nums.sort()
    result = []
    n = len(nums)
    for i in range(n):
        if i > 0 and nums[i] == nums[i-1]:
            continue
        l = i + 1
        r = n - 1
        while l < r:
            s = nums[i] + nums[l] + nums[r]
            if s < 0:
                l += 1
            elif s > 0:
                r -= 1
            else:
                triplet = [nums[i], nums[l], nums[r]]
                result.append(triplet)
                while l < r and nums[l] == nums[l+1]:
                    l += 1
                while l < r and nums[r] == nums[r-1]:
                    r -=1
                l += 1
                r -= 1
    return result
print(threeSum(nums))
