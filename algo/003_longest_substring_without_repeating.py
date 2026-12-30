# 第 6 周 · 算法 3：无重复字符的最长子串
#
# 题目
#   给一个字符串 s，找出其中不含重复字符的最长子串的长度。
#
# 示例
#   "abcabcbb" → 3     （"abc"）
#   "bbbbb"    → 1     （"b"）
#   "pwwkew"   → 3     （"wke"）
#   ""         → 0
#
# 这是第一道「滑动窗口」题。窗口 = [left, right] 一段，right 往前走；
# 遇到重复就收缩 left。窗口里保证没有重复字符。
#
# 思路（想 20 分钟再看）
#   last = {}                  # 字符 → 它最后出现的位置
#   left = 0; ans = 0
#   for right, ch in enumerate(s):
#       if ch in last and last[ch] >= left:
#           left = last[ch] + 1   # 重复了，左边界跳过上次的位置
#       last[ch] = right
#       ans = max(ans, right - left + 1)
#   return ans
#
# 提示（卡 20 分钟再看）
#   · 为什么是 last[ch] + 1？因为重复字符本身那次也要从窗口里去掉
#   · 为什么条件里要"last[ch] >= left"？防止用窗口外已经过期的位置把 left 往回拉
#   · 先写暴力版（对每个起点往后找）跑通，再改成滑窗
#
# 验收：4 组示例全过（含空串）。

# ↓↓↓ 从这里开始写 ↓↓↓
s = "pwwkew"
def max_len(s):
    last = {}
    left = 0
    ans = 0
    for right,ch in enumerate(s):
        if ch in last and last[ch] >= left:
            left = last[ch] + 1
        last[ch] = right
        ans = max(ans,right - left + 1)
    return ans
print(max_len(s))
