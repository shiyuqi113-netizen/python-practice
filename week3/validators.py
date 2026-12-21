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
if __name__ == "__main__":
    print(is_valid("()"))  # True
    print(is_valid("(])"))  # False
    print(is_valid("([)]"))  # False