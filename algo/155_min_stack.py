# 第 7 周预热 · 算法 155：最小栈
#
# 元旦轻量日，只做这一题。它是「栈」的第一课——第 7 周正式开始栈与队列。
#
# 题目
#   设计一个栈，支持四个操作，且每个操作都是 O(1)：
#     push(x)    把 x 压入栈
#     pop()      弹出栈顶
#     top()      看栈顶元素
#     get_min()  取栈里的最小值
#
# 示例（按顺序调用）
#   MinStack()
#   push(-2); push(0); push(-3)
#   get_min() → -3
#   pop()
#   top()     → 0
#   get_min() → -2
#
# 考点：用一个「辅助栈」同时记录每个时刻的最小值。
#   主栈正常放元素；辅助栈在每次 push 时，把「当前最小值」压进去：
#       min_stack.append(min(x, min_stack[-1]))  （空栈时直接 append(x)）
#   pop 时两个栈一起 pop，get_min 就是 min_stack[-1]。
#
# 提示（卡 20 分钟再看）
#   · class MinStack:  __init__ 里建两个列表
#   · 为什么不能只存一个 min 变量？因为 pop 掉当前最小值后，得知道"上一个最小值"是谁
#   · 如果忘了这一点，先想「[5, 3, 7] 弹掉 3 之后最小值该是几」
#
# 验收：按上面示例的顺序调用，四个输出对（-3 / 0 / -2）。

# ↓↓↓ 从这里开始写 ↓↓↓
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []
    def push(self, x):
        self.stack.append(x)
        if not self.min_stack:
            self.min_stack.append(x)
        else:
            self.min_stack.append(min(x, self.min_stack[-1]))
    def pop(self):
        self.stack.pop()
        self.min_stack.pop()
    def top(self):
        return self.stack[-1]
    def get_min(self):
        return self.min_stack[-1]   

ms = MinStack()
ms.push(-2)
ms.push(0)
ms.push(-3)
print(ms.get_min())    # -3
ms.pop()
print(ms.top())        # 0
print(ms.get_min())    # -2
