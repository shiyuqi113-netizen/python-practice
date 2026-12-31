# 第 6 周 · 算法 73：矩阵置零
#
# 题目
#   给一个 m × n 的矩阵 matrix，如果某个元素是 0，就把它的整行和整列都置为 0。
#   必须原地修改 matrix。
#
# 示例
#   [[1,1,1],        [[1,0,1],
#    [1,0,1],   →    [0,0,0],
#    [1,1,1]]         [1,0,1]]
#
# 先写「直接版」，再写「原地版」：
#   直接版：先扫一遍，记下哪些行、哪些列含 0（两个 set），再扫第二遍置 0。
#   原地版（进阶）：用第一行、第一列本身作为"标记"，省掉额外的 set。
#
# 提示（卡 25 分钟再看）
#   · 直接版：
#       rows, cols = set(), set()
#       for i in range(len(matrix)):
#           for j in range(len(matrix[0])):
#               if matrix[i][j] == 0: rows.add(i); cols.add(j)
#       第二遍：if i in rows or j in cols: matrix[i][j] = 0
#   · 注意：在「第二遍」才开始改，不要在「第一遍」里边扫边改——否则会把后面本来不是 0 的也改了
#   · 这题的坑是「边扫边改」——想清楚为什么错
#
# 验收：1 组示例全过（额外自己造一个：[[0,1],[1,1]] → [[0,0],[0,1]]）。

# ↓↓↓ 从这里开始写 ↓↓↓
matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
def fun(matrix):
    rows, cols = set(), set()
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] == 0:
                rows.add(i)
                cols.add(j)
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if i in rows or j in cols:
                matrix[i][j] = 0
    return matrix
print(fun(matrix))