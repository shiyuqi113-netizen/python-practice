# 第 5 周 · 算法 205：同构字符串
#
# 题目
#   给两个字符串 s 和 t，判断它们是否同构：s 里的每个字符都能被 t 里的字符「一对一」替换得到 t。
#   同一个字符必须映射到同一个字符；不同字符不能映射到同一个字符（一一对应）。
#
# 示例
#   "egg", "add"   → True    （e→a, g→d）
#   "foo", "bar"   → False   （o 既→a 又→r）
#   "paper", "title" → True
#   "ab", "aa"     → False
#
# 思路
#   用两个 dict 互相检查：
#     一个记 s 的字符 → t 的字符；一个记 t 的字符 → s 的字符
#   遍历两个字符串（zip），首次见面就记下映射；已见过就比对，不一致返回 False。
#
# 提示（卡 20 分钟再看）
#   · for a, b in zip(s, t): （zip 把两个等长序列配对，你可以查一下它）
#   · 只记一个方向的 dict 不够——"ab"→"aa" 就会漏掉（a 和 b 都映射到 a）
#   · 两个方向的 dict 都检查一遍
#
# 验收：4 组示例全过。

# ↓↓↓ 从这里开始写 ↓↓↓
s = "egg"
t = "add"
def isIsomorphic(s,t):
    if len(s) != len(t):
        return False
    s_dict = {}
    t_dict = {}
    for a,b in zip(s,t):
        if a in s_dict:
            if s_dict[a] != b:
                return False
        else:
            s_dict[a] = b
        if b in t_dict:
            if t_dict[b] != a:
                return False
        else:
            t_dict[b] = a
    return True

print(isIsomorphic(s,t))
        

