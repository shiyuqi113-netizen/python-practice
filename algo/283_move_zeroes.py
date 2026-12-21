# 第 3 周 · 算法 283：移动零
#
# 题目
#   给一个列表 nums，把所有 0 移到末尾，同时保持非零元素的相对顺序。
#   必须原地操作，不能建新列表。
#
# 示例
#   [0, 1, 0, 3, 12] → [1, 3, 12, 0, 0]
#   [0]              → [0]
#   [1, 2, 3]        → [1, 2, 3]
#
# 思路（想 15 分钟再看）
#   还是「快慢指针」：slow 指向下一个要放非零数的位置。
#   扫一遍：
#     遇到非 0 → 把它换到 nums[slow]，slow += 1
#     遇到 0   → 跳过
#   扫完之后，slow 后面的位置全是 0（不用再管了吗？想清楚）
#
# 提示（卡 20 分钟再看）
#   · for i in range(len(nums)): if nums[i] != 0: nums[slow], nums[i] = nums[i], nums[slow]; slow += 1
#   · 上面那行就是全部核心。写完想：为什么不用在最后再填 0？
#   · 如果先想到的是「用两个列表」，那也写一遍（不算进度），再改掉
#
# 验收：3 组示例全过。

# ↓↓↓ 从这里开始写 ↓↓↓
nums = [0, 1, 0, 3, 12]
slow = 0
for fast in range(len(nums)):
    if nums[fast] != 0:
        nums[slow] = nums[fast]
        slow += 1
for i in range(slow, len(nums)):
    nums[i] = 0
print(nums)