# 第 6 周 · 算法 128：最长连续序列
#
# 题目
#   给一个未排序的整数数组 nums，找出最长连续序列的长度（元素可以不相邻）。
#   要求 O(n)，不要先排序。
#
# 示例
#   [100, 4, 200, 1, 3, 2] → 4       （1, 2, 3, 4）
#   [0, 3, 7, 2, 5, 8, 4, 6, 0, 1] → 9
#   [] → 0
#
# 考点：用 set 把「查一个数存不存在」变成 O(1)。
#
# 思路（想 20 分钟再看）
#   把 nums 全放进 set。对每个数 x：
#     如果 x-1 **不在** set 里 → x 是一个连续序列的起点 → 往后数 x+1, x+2… 直到断掉
#     如果 x-1 在 set 里 → x 不是起点，跳过（不然会重复数）
#   这样每个数只被访问常数次 → O(n)
#
# 提示（卡 20 分钟再看）
#   · num_set = set(nums)
#   · for x in num_set: if x - 1 in num_set: continue
#   · 长度：length = 1; while x + length in num_set: length += 1
#   · 为什么「只在起点数」能保证 O(n)？每个数只在它所属序列里被数一次
#
# 验收：3 组示例全过。

# ↓↓↓ 从这里开始写 ↓↓↓
nums = [100, 4, 200, 1, 3, 2]
def fun(nums):
    num_set = set()
    total_len = 0 
    for num in nums:
        num_set.add(num)
    for i in num_set:
        cur_len = 1
        if i-1 in num_set:
            continue
        while i+1 in num_set:
            cur_len += 1
            i += 1
        total_len = max(total_len,cur_len)
    return total_len
print(fun(nums))
