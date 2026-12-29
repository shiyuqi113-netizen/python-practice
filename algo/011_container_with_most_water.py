# 第 6 周 · 算法 11：盛最多水的容器
#
# 题目
#   给一个长度数组 height（每个位置是一根竖线的高度），选两条线 x、y，
#   它们和底部围成一个容器，能装的水 = min(height[x], height[y]) * (y - x)。
#   求能装的最大水量。
#
# 示例
#   [1, 8, 6, 2, 5, 4, 8, 3, 7] → 49   （x=1 高 8，y=8 高 7 → min=7×7=49）
#   [1, 1]                      → 1
#
# 思路
#   左右两个指针，初始在最两端（宽度最大）。
#   每次算面积：min(height[l], height[r]) * (r - l)；更新最大值。
#   然后 **移动较矮的那一边**（往里收）——为什么？因为宽度只会变小，
#   只有可能遇到更高的柱子才可能让面积变大；高的那边留着不动。
#
# 提示（卡 20 分钟再看）
#   · while l < r: … l += 1 / r -= 1
#   · 移动哪个：if height[l] < height[r]: l += 1 else: r -= 1
#   · 这题的「正确性直觉」比代码重要——面试会让你解释为什么移动矮的那边不会漏掉最优解
#
# 验收：2 组示例全过。

# ↓↓↓ 从这里开始写 ↓↓↓
height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
def all_rain(height):
    left = 0
    right = len(height) - 1
    max_water = 0
    while left < right:
        cur_water = min(height[left], height[right]) * (right - left)
        max_water =max(max_water, cur_water)
        if height[left] < height[right]:
            left += 1
        else:
            right -=1
    return max_water
print(all_rain(height))