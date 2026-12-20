# 第 3 周 · 算法 014：最长公共前缀
#
# 题目
#   给一个字符串列表 strs，找它们的最长公共前缀。没有就打印空字符串 ""。
#
# 示例
#   ["flower", "flow", "flight"]  → "fl"
#   ["dog", "racecar", "car"]     → ""
#   ["a"]                         → "a"
#   [""]                          → ""
#
# 思路（想 15 分钟再看）
#   · 拿第一个串当「候选」，逐个和后面的串比：走到第一处不同就截短候选
#   · 候选和某个串没有任何公共前缀时，直接打印 "" 结束（后面不用比了）
#
# 提示（卡 20 分钟再看）
#   · 一个字符串可以 for ch in s 遍历，或 s[i] 取第 i 个
#   · 两串的公共前缀长度：从 0 开始比到不同为止；注意别越界
#   · 写法参考：把 strs[0] 当 prefix，每次发现它比 strs[i] 长，或后面不同，就切掉
#
# 验收：4 组示例全过。

# ↓↓↓ 从这里开始写 ↓↓↓
strs = ["flower", "flow", "flight"]
if not strs:
    print("")
else:
    prefix = strs[0]
    for s in strs[1:]:
        min_length = min(len(prefix), len(s))
        count = 0
        while count < min_length and prefix[count] == s[count]:
            count += 1 
        prefix = prefix[:count]
        if not prefix:
            break
    print(prefix)
