# 第 3 周 · 算法 020：有效的括号
#
# 题目
#   给定一个只含 () [] {} 的字符串 s，判断它是否有效。
#   有效 = 左括号必须用同类型的右括号闭合，且顺序正确。空字符串算有效。
#
# 示例
#   "()"      → True
#   "()[]{}"  → True
#   "(]"      → False
#   "([)]"    → False
#   "{[]}"    → True
#
# 考点：用 list 当「栈」（后进先出）。
#   遇到左括号 → 压栈（append）
#   遇到右括号 → 看栈顶是不是它对应的左括号（pop / [-1]），不是就 False
#   扫完整个串 → 栈必须为空
#
# 你需要的新写法：把右括号映射到左括号，用 dict 查
#   pairs = {")": "(", "]": "[", "}": "{"}
#
# 提示（卡 25 分钟再看）
#   · 空栈时遇到右括号 → 直接 False（不然会 IndexError）
#   · 全部处理完：return/print len(stack) == 0
#   · 这题答案最好写成「一个函数」——正好用上今天学的函数。
#
# 验收：5 组示例全过。

# ↓↓↓ 从这里开始写 ↓↓↓
s = "{[]}"
def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for signal in s:
        if signal in pairs.values():  # 左括号
            stack.append(signal)
        elif signal in pairs.keys():  # 右括号
            if len(stack) == 0 or stack[-1] != pairs[signal]:  # 空栈或不匹配
                return False
            stack.pop()  # 匹配成功，弹出栈顶
    return len(stack) == 0  # 扫完整个串，栈必须为空
print(is_valid(s))
