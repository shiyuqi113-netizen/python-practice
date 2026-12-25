# 第 4 周 · 算法 242：有效的字母异位词
#
# 题目
#   给两个字符串 s 和 t，如果 t 是 s 的字母异位词（字母种类和各字母出现次数都相同，
#   顺序可以不同），打印 True，否则 False。
#
# 示例
#   "anagram", "nagaram" → True
#   "rat", "car"         → False
#   "a", "ab"            → False
#
# 写两种方法，各跑一遍：
#   方法 A：sorted(s) == sorted(t)（一行，但 O(n log n)）
#   方法 B：用 dict 数 s 的字符频率，再遍历 t 逐个数掉（O(n)）
#   注意先比长度：长度不一样直接 False（能省事，也是之后"先判边界"的习惯）
#
# 提示（B 卡 20 分钟再看）
#   · counts = {}; for ch in s: counts[ch] = counts.get(ch, 0) + 1
#   · 遍历 t：没这个键或已经耗尽 → False；否则 counts[ch] -= 1
#   · 最后全为 0 → True
#
# 验收：3 组示例全过。

# ↓↓↓ 从这里开始写 ↓↓↓
s = "anagram"
t = "nagaram"
#方法A
print(sorted(s)==sorted(t))
#方法B
if len(s)!=len(t):
    print(False)
else:
    dict_str = {}
    for ch in s:
        dict_str[ch] = dict_str.get(ch,0) + 1
    for ch in t:
        dict_str[ch] -= 1
    flag = True
    for v in dict_str.values():
        if v!=0:
            flag = False
    print(flag)

