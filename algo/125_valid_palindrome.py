# 第 4 周 · 算法 125：验证回文串
#
# 题目
#   给一个字符串 s，如果它是回文串（忽略大小写、忽略非字母数字字符），打印 True，否则 False。
#
# 示例
#   "A man, a plan, a canal: Panama" → True
#   "race a car"                     → False
#   " "                              → True
#
# 思路
#   双指针：left 从左、right 从右往中间走；
#   遇到非字母数字的字符就跳过；两边都合法时比较（先转小写），不同就 False；
#   全部走完没矛盾 → True。
#
# 提示（卡 25 分钟再看）
#   · 判断是不是字母数字：ch.isalnum()
#   · 转小写：ch.lower()
#   · 内部用 while left < right: 而不是 for——因为要能"跳过"指针
#   · 两个内层 while 跳过非法字符时，也要检查 left < right（不然会越界）
#
# 验收：3 组示例全过。

# ↓↓↓ 从这里开始写 ↓↓↓
s = "A man, a plan, a canal: Panama"
left = 0
right = len(s) - 1
flag = True
while left <= right:
    while left < right and s[left].isalnum() == False:
        left += 1
    while left < right and s[right].isalnum() == False:
        right -= 1
    if s[left].lower() != s[right].lower():
        flag = False
        break
    left += 1
    right -= 1
print(flag)