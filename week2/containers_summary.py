# 第 2 周 · 速览：tuple 与 set
#
# 这是第 2 周清单里最后两项。和 list / dict 放在一张表里看：
#
# | 类型  | 写法        | 有序？ | 能改？ | 允许重复？ | 怎么找 |
# |-------|-------------|--------|--------|------------|--------|
# | list  | [1, 2, 3]   | 是     | 能     | 允许       | 下标（位置） |
# | tuple | (1, 2, 3)   | 是     | 不能   | 允许       | 下标（位置） |
# | set   | {1, 2, 3}   | 否     | 能     | 不允许     | 判断「在不在」 |
# | dict  | {"a": 1}    | 是(3.7+) | 能   | 键不能重复 | 键（名字） |
#
# ── tuple（元组）：不可变、有序 ─────────────────
#   point = (3, 5)
#   point[0]          → 3
#   x, y = point      → 解包，x=3, y=5
#   t = (1,)          → 单元素 tuple 必须带逗号；不带逗号的 (1) 只是整数 1
#   point[0] = 9      → TypeError（不可改）
#   什么时候用：一组固定不动的值（坐标、RGB 颜色、一次返回多个结果）
#
# ── set（集合）：无序、不重复 ───────────────────
#   s = {1, 2, 2, 3}       → {1, 2, 3}，自动去重
#   s.add(4) / s.remove(2) / 4 in s
#   a & b  交集    a | b  并集    a - b  差集
#   set([3, 1, 3])         → 给列表去重
#   ⚠️ set 没有下标：s[0] 会 TypeError；打印顺序也不保证
#   什么时候用：去重、判断「有没有」、集合运算
#
# ═══ 6 个任务 ══════════════════════════════════
#
# 任务 1：用 set 给 [3, 1, 4, 1, 5, 9, 2, 6, 5, 3] 去重，打印去重后的结果和元素个数。
#
# 任务 2：a = {1, 2, 3, 4}、b = {3, 4, 5, 6}，打印交集、并集、差集（a 有而 b 没有）。
#
# 任务 3：用 in 判断 5 在不在 a 里、在不在 b 里，各打一行。
#
# 任务 4：point = (3, 5)，打印 point[0]；用 x, y = point 解包，打印 x 和 y。
#
# 任务 5：验证 (5) 和 (5,) 的类型（type(...) 打印出来）；
#         再试着改 tuple 的元素，用 try/except 接住 TypeError，把错误打印出来。
#
# 任务 6：同一组数据 [1, 2, 2, 3]，分别建成 list、tuple、set，打印各自的类型和内容。
#
# ═══ 想清楚再写（写在注释里）═══
# 1. 为什么 set 没有下标？
# 因为 set 是无序的，元素没有固定位置，所以不能通过下标访问。
# 2. 都有了 list，为什么还要 tuple？
# 因为 tuple 是不可变的，适合表示一组固定不变的数据，比如坐标、RGB 颜色等。

# ↓↓↓ 从这里开始写 ↓↓↓
#任务一
data = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
set_data = set(data)
count_data = len(set_data)
print(set_data, count_data)
#任务二
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a & b)  #交集
print(a | b)  #并集
print(a - b)  #差集
#任务三
print(5 in a)
print(5 in b)
#任务四
point = (3, 5)
print(point[0])
x, y = point
print(x, y)
#任务五
print(type((5)))   #<class 'int'>
print(type((5,)))  #<class 'tuple'>
try:
    point[0] = 9
except TypeError as e:
    print(e)
#任务六
list_data = [1, 2, 2, 3]
tuple_data = (1, 2, 2, 3)
set_data = {1, 2, 2, 3}
print(type(list_data), list_data)
print(type(tuple_data), tuple_data)
print(type(set_data), set_data)