# 第 3 周 · 算法 026：删除有序数组中的重复项
#
# 题目
#   给一个非递减排序的整数列表 nums。原地删除重复元素，使每个元素只出现一次，
#   并打印：新的长度 k，以及 nums 的前 k 个元素。
#
# 示例
#   [1, 1, 2]                → 长度 2，[1, 2]
#   [0, 0, 1, 1, 1, 2, 2, 3, 3, 4] → 长度 5，[0, 1, 2, 3, 4]
#   [1, 2, 3]                → 长度 3，[1, 2, 3]
#
# 要求
#   1. 原地修改 nums，不要建新列表。
#   2. 不许用 set（会丢顺序的保证，也不是原地）。
#   3. O(n) 一趟扫完。用「快慢指针」：
#        slow 指向「已确定的最后一个唯一元素」的位置
#        fast 负责往后扫；发现不同的值，就把它写到 slow+1 处，slow 后移
#
# 提示（卡 25 分钟再看）
#   · 空列表要单独处理（返回 0），不然 nums[0] 会 IndexError
#   · 初始 slow = 0；fast 从 1 到 len(nums)-1
#   · 相等 → 不写；不等 → slow += 1; nums[slow] = nums[fast]
#   · 最后打印 slow + 1 和 nums[:slow+1]
#
# 验收：3 组示例全过。

# ↓↓↓ 从这里开始写 ↓↓↓
nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
if not nums:
    print(0, [])
else:
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    print(slow + 1, nums[:slow + 1])

