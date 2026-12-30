# 第 6 周 · 算法 49：字母异位词分组
#
# 题目
#   给一个字符串列表 strs，把所有字母异位词分到一组，打印分组后的结果。
#   异位词 = 字母种类和次数相同、顺序不同（"eat"、"tea"、"ate"）。
#
# 示例
#   ["eat", "tea", "tan", "ate", "nat", "bat"]
#   → [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
#
# 考点：dict 的键可以是任何「不可变、可哈希」的东西。
#   你是第 2 周学的 dict；今天用它来分组：
#   按 "排好序的字母" 当 key，原词放进同一个 list。
#
# 思路（想 15 分钟再看）
#   groups = {}
#   for word in strs:
#       key = "".join(sorted(word))       # 排序后的串，异位词必然相同
#       groups.setdefault(key, []).append(word)
#   最后打印 list(groups.values())
#
# 提示（卡 20 分钟再看）
#   · "eat"、"tea" → 排序都是 "aet"——这就是 key
#   · setdefault(key, [])：键不存在就建一个空列表再返回，比 if key not in groups 少两行
#   · 也可以用 tuple(sorted(word)) 当 key（元组可哈希）——两种都试试
#   · 打印时分组顺序不重要，但每组里保持原顺序
#
# 验收：1 组示例全过，输出分组与示例一致（组内顺序可以不同）。

# ↓↓↓ 从这里开始写 ↓↓↓
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
def sort_strs(strs):
    groups = {}
    for word in strs:
        key = "".join(sorted(word))
        groups.setdefault(key,[]).append(word)
    print(list(groups.values()))
sort_strs(strs)