# 第 4 周 · 算法 58：最后一个单词的长度
#
# 题目
#   给一个由单词和空格组成的字符串 s，返回最后一个单词的长度。
#   单词是只含非空格字符的连续段。字符串末尾可能有空格。
#
# 示例
#   "Hello World"            → 5
#   "   fly me   to   the moon  " → 4
#   "luffy is still joyboy"  → 6
#
# 思路
#   从末尾开始：先跳过末尾的空格；然后从右往左数，数到空格或开头为止。
#
# 提示（卡 20 分钟再看）
#   · i = len(s) - 1; while i >= 0 and s[i] == ' ': i -= 1
#   · count = 0; while i >= 0 and s[i] != ' ': count += 1; i -= 1
#   · 也可以用 s.split() —— 但自己写一遍双指针，再对比 split 的写法
#
# 验收：3 组示例全过。

# ↓↓↓ 从这里开始写 ↓↓↓
s = "   fly me   to   the moon  "
i = len(s) - 1
while i >= 0 and s[i] == " ":
    i -= 1
count = 0
while i >=0 and s[i] != " ":
    count += 1
    i -= 1
print(count)
