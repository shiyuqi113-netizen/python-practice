# 第 4 周 · 算法 66：加一
#
# 题目
#   给一个整数数组 digits，表示一个非负整数（最高位在最前面）。
#   对这个数加 1，打印加 1 后的新数组。
#
# 示例
#   [1, 2, 3] → [1, 2, 4]
#   [9, 9]    → [1, 0, 0]
#   [9]       → [1, 0]
#   [1, 9, 9] → [2, 0, 0]
#
# 思路
#   从最后一位开始：小于 9 就直接加 1 结束；等于 9 就变 0 继续往前进位；
#   如果全部都是 9，最后在最前面插一个 1。
#
# 提示（卡 20 分钟再看）
#   · 从后往前遍历：for i in range(len(digits) - 1, -1, -1):
#   · 遇到 < 9 → digits[i] += 1，然后直接 print 并结束（用 return 或 break / exit）
#   · 遇到 9 → digits[i] = 0，继续循环
#   · 循环正常走完还没结束 → 说明全是 9：digits.insert(0, 1)
#
# 验收：4 组示例全过。

# ↓↓↓ 从这里开始写 ↓↓↓
digits = [1, 2, 3]
for i in range(len(digits) - 1, -1, -1):
    if digits[i] < 9: 
        digits[i] += 1
        break
    else:
        digits[i] = 0
if digits[0] == 0: # 循环没提前 break → 全是 9
    digits.insert(0, 1)

print(digits)