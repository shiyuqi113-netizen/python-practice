# 第 2 周 · 算法 387：字符串中的第一个唯一字符
#
# 题目
#   给一个字符串 s，找出第一个「只出现一次」的字符，返回它的下标。没有就返回 -1。
#
# 示例
#   "leetcode"      → 0    （'l' 只出现一次）
#   "loveleetcode"  → 2    （'v' 只出现一次）
#   "aabb"          → -1    （全都出现两次）
#
# 这题是 dict 的第二个经典用途：计数。
#   dict 不只存「张三 → 78」，也可以存「字符 'e' → 它出现了几次」。
#
# 你需要的新东西（`get` 的第二个参数）
#   counts = {}
#   counts.get("a", 0)   # 键存在就返回它的值；不存在就返回 0（不报错）
#   这一手是做计数器的标准姿势：counts[ch] = counts.get(ch, 0) + 1
#
# 思路（想 15 分钟再看）
#   1. 先用一个 dict 数清楚每个字符出现几次
#   2. 再从左往右（enumerate）走一遍，第一个 counts[ch] == 1 的字符，打印它的下标
#   3. 一个都没找到，打印 -1
#
# 验收：3 组示例全过。

# ↓↓↓ 从这里开始写 ↓↓↓
s = "loveleetcode"
counts = {}
for ch in s:
    counts[ch] = counts.get(ch, 0) + 1
for i, ch in enumerate(s):
    if counts[ch] == 1:
        print(i)
        break
else:
    print(-1)
