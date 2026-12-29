# 第 6 周 · numpy 入门
#
# 目标：会用「数组」代替 for 循环做批量运算。这是后面所有深度学习代码的前提。
#
# 先装（在 python-practice 目录）：
#   ..\.venv\Scripts\python.exe -m pip install numpy
# 超时的话加代理：
#   ..\.venv\Scripts\python.exe -m pip install numpy --proxy http://127.0.0.1:7897 --timeout 15
# 装完：..\.venv\Scripts\python.exe -m pip freeze > requirements.txt
# 然后看一眼 requirements.txt 里是不是多了 numpy==...（应该 6 行左右）
#
# ═══ 概念 ═════════════════════════════════════════
#
# import numpy as np
#
# a = np.array([1, 2, 3, 4])       # 一切从 np.array 开始
# a.shape      → (4,)              # 形状
# a.dtype      → int64             # 元素类型
#
# b = np.array([[1, 2, 3], [4, 5, 6]])   # 2 行 3 列
# b.shape      → (2, 3)
# b[0, 1]      → 2                  # 第 0 行第 1 列（还是从 0 开始）
# b[:, 0]      → 第 0 列
# b[1]         → 第 1 行
# b[0, :2]     → 第 0 行的前两个
#
# 生成: np.zeros(3) / np.ones((2, 3)) / np.arange(0, 10, 2)
#
# 向量化运算（不用写 for 循环！）
#   a + 1, a * 2, a ** 2, a + a
#
# 布尔索引
#   a[a > 2]     → 所有大于 2 的元素
#
# 聚合
#   a.sum()  a.mean()  a.max()  a.min()
#   二维：b.sum(axis=0) 是每列的和；b.sum(axis=1) 是每行的和
#
# 广播（一个形状被"自动撑开"去对齐另一个）
#   a + np.array([10, 20, 30, 40])   → 对应位置相加
#   b + np.array([10, 20, 30])       → 每行都加同一组
#
# ═══ 6 个任务 ═══════════════════════════════════
#
# 任务 1：a = np.array([3, 1, 4, 1, 5, 9])，打印 shape 和 dtype。
#
# 任务 2：切片与筛选：a[2:5]、a[::-1]、a[a > 3]，各打印。
#
# 任务 3：b = np.arange(1, 7).reshape(2, 3)，打印 b；
#         再打印 b[0]、b[:, 1]、b[1, 2]。
#
# 任务 4：聚合：b.sum()、b.sum(axis=0)、b.sum(axis=1)、b.mean()，各打印。
#
# 任务 5：广播：b + 10、b * 2、np.array([10, 20, 30]) + b，各打印。
#
# 任务 6：性能对比。造 100 万个数的平方和：
#           list 版本：for 循环累加 x*x（用 time.perf_counter() 计时）
#           numpy 版本：arr = np.array(...); (arr * arr).sum()（同样计时）
#           打印两个耗时和两个结果，确认相等。
#
# ═══ 两个必答题（写在注释里）══════════════════════
# 1. numpy 为什么比 Python 循环快？（一句话，说核心原因）
# numPy 的运算在底层 C 实现、连续内存存储，用向量化运算避开了 Python 循环的逐元素解释开销
# 2. axis=0 和 axis=1 分别意味着什么？（用 b 的形状 (2,3) 回答）
# axis=0：沿着行方向压缩（跨行，保留列），求和后形状变成 (3,)
# axis=1：沿着列方向压缩（跨列，保留行），求和后形状变成 (2,)

# ↓↓↓ 从这里开始写 ↓↓↓
import numpy as np
#任务一
a = np.array([3, 1, 4, 1, 5, 9])
print(a.shape)
print(a.dtype)
#任务二
print(a[2:5])
print(a[::-1])
print(a[a > 3])
#任务三
b = np.arange(1,7).reshape(2,3)
print(b)
print(b[0])
print(b[:,1])
print(b[1,2])
#任务四
print(b.sum())
print(b.sum(axis=0))
print(b.sum(axis=1))
print(b.mean())
#任务五
print(b + 10)
print(b * 2)
print(np.array([10,20,30]) + b)
#任务六
import time
data = list(range(1000000))
# list for 循环版本
start = time.perf_counter()
sum_list = 0
for x in data:
    sum_list += x * x
end = time.perf_counter()
time_list = end - start

# numpy 版本
arr = np.array(data)
start = time.perf_counter()
sum_np = (arr * arr).sum()
end = time.perf_counter()
time_np = end - start

print(f"list 结果: {sum_list}, 耗时: {time_list:.4f} s")
print(f"numpy 结果: {sum_np}, 耗时: {time_np:.4f} s")
print(f"结果是否相等: {sum_list == sum_np}")