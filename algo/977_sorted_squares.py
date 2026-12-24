# 第 4 周 · 算法 977：有序数组的平方
#
# 题目
#   给一个按非递减排序的整数数组 nums（可能含负数），返回每个元素的平方组成的新数组，
#   要求结果仍然按非递减排序。
#
# 示例
#   [-4, -1, 0, 3, 10] → [0, 1, 9, 16, 100]
#   [-7, -3, 2, 3, 11] → [4, 9, 49, 121, 169]
#
# 两种写法，都写一遍：
#   A：直接算平方再排序（sorted）—— 简单，但 O(n log n)
#   B：双指针 —— 因为平方后，最大值只可能来自最左或最右，从两端往中间收 O(n)
#
# 提示（B 卡 20 分钟再看）
#   · 新建一个结果数组，从最后一个位置往里填
#   · 比较 nums[l]**2 和 nums[r]**2，大的那个放到结果末尾，对应指针往中间走
#
# 验收：2 组示例全过（A、B 各跑一遍）。

# ↓↓↓ 从这里开始写 ↓↓↓
nums = [-4, -1, 0, 3, 10]
#方法一
res1 = []
for p in nums:
    res1.append(p*p)
print(sorted(res1))
#方法二
n=len(nums)
res2 = [0]*n
p=len(nums)-1
left=0
right=n-1
while left<=right:
    if nums[left]**2>=nums[right]**2:
        res2[p]=nums[left]**2
        left+=1
    else:
        res2[p]=nums[right]**2
        right-=1
    p-=1
print(res2)