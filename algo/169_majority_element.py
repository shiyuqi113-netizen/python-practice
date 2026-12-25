# 第 4 周 · 算法 169：多数元素
#
# 题目
#   给一个长度为 n 的数组 nums，其中有一个元素出现次数超过 n/2。找出并打印它。
#   （题目保证一定存在）
#
# 示例
#   [3, 2, 3]                → 3
#   [2, 2, 1, 1, 1, 2, 2]    → 2
#   [1]                      → 1
#
# 写两种方法，各跑一遍：
#   方法 A（dict 计数）：数每个数出现几次，找 count > n // 2 那个。
#   方法 B（摩尔投票）：一遍扫，维护 candidate 和票数：
#       票数 = 0 → 换 candidate；数字 == candidate → 票数 +1；否则 -1。
#       最后剩下的 candidate 就是答案。O(1) 额外空间。
#
# 提示（B 卡 20 分钟再看）
#   · candidate = None, votes = 0
#   · for n in nums: if votes == 0: candidate = n ... 
#   · 为什么会成立：多数元素数量 > 一半，成对抵消后它还剩。
#
# 验收：3 组示例全过（A、B 各跑一遍）。

# ↓↓↓ 从这里开始写 ↓↓↓
nums = [2, 2, 1, 1, 1, 2, 2]
#方法A
n = len(nums)
dict_num = {}
for num in nums:
    dict_num[num]=dict_num.get(num,0)+1
for k,v in dict_num.items():
    if v>n/2:
        print(k)
#方法B
count = 0
candidate = None
for num in nums:
    if count == 0:
        candidate = num
    if num == candidate:
        count += 1
    else:
        count -=1
print(candidate)