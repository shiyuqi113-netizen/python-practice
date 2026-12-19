# 第 3 周 · 算法 136：只出现一次的数字
#
# 题目
#   给一个非空整数列表 nums，除了某个元素只出现一次，其余每个元素都出现恰好两次。
#   找出那个只出现一次的数。
#
# 示例
#   [2, 2, 1]       → 1
#   [4, 1, 2, 1, 2] → 4
#   [1]             → 1
#
# 两种做法，都写一遍：
#   做法 A（用 dict 计数）：数每个数出现几次，找次数为 1 的那个。
#   做法 B（异或，一行）：x ^ x = 0，x ^ 0 = x ——把全部数异或起来，成对的全消掉。
#
# 提示
#   · 做法 B：ans = 0; for n in nums: ans ^= n; print(ans)
#   · 异或 ^ 的性质：相同为 0，不同为 1，且和顺序无关。
#
# 验收：3 组示例全过。B 的做法用 print 直接输出，不要多写 if。

# ↓↓↓ 从这里开始写 ↓↓↓
nums = [4, 1, 2, 1, 2]
# 做法 A：用 dict 计数
def single_number_dict(nums):
    counts = {}
    for n in nums:
        counts[n] = counts.get(n, 0) + 1
    for n, count in counts.items():
        if count == 1:
            return n
print(single_number_dict(nums))
# 做法 B：异或，一行
def single_number_xor(nums):
    ans = 0
    for n in nums:
        ans ^= n
    return ans
print(single_number_xor(nums)) 