# 第 4 周 · 调试练习：3 个 bug
#
# 每段代码都有一处问题。你的任务：找出它、修好它，并在每段下面用一行注释写清原因。
# 方法（按顺序试）：先看报错（traceback）；再 print 中间变量；还不行就用断点。
#
# ═══ 段 1：平均值（会崩）════════════════════
# 报错测试：average([]) 会怎样？
# 修好标准：average([]) 返回 0（空列表没有平均值，约定为 0），average([1,2,3]) 是 2.0
def average(nums):
    if len(nums)==0:
        return 0
    else:
        return sum(nums) / len(nums)

print(average([1, 2, 3]))
print(average([])) #原始代码会报除零异常


# ═══ 段 2：字符计数（会崩）══════════════════
# 报错测试：count_chars("aab") —— 先猜会报什么，再跑
# 修好标准：返回 {"a": 2, "b": 1}
def count_chars(s):
    counts = {}
    for ch in s:
        counts[ch]=counts.get(ch,0) + 1
    return counts

print(count_chars("aab"))#原始代码会报KeyError异常


# ═══ 段 3：找最大值（不崩，但结果错）════════
# 这个更难：不报错，只是对某些输入给出错误答案。
# 测试：find_max([-3, -1, -2]) 应该返回 -1。先猜它返回什么，再跑。
def find_max(nums):
    m = nums[0]
    for n in nums:
        if n > m:
            m = n
    return m

print(find_max([-3, -1, -2]))#原始代码只能找出列表中最大值非负的情况


# ═══ 附加：段 1 的"修好"和段 3 的"修好"有什么共同点？════
# 想不出来就跳过——这是个提示，不是任务。


# ↓↓↓ 改完把三段都取消注释、跑一遍 ═════════════
