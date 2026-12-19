# 第 3 周 · 第 1 课：函数
#
# 目标：把重复的代码抽成一个「名字」，用参数喂数据、用 return 拿结果。
# 这一课之后你写的东西会从「一长段脚本」变成「几个能复用的零件」。
#
# ═══ 概念 ═════════════════════════════════════════
#
# 定义与调用
#   def add(a, b):          # def 名字(参数):
#       return a + b        # return 把结果交回去
#
#   result = add(2, 3)      # 5
#
# 没有 return → 返回 None
#   def say_hi(name):
#       print("hi", name)
#   x = say_hi("张三")      # 屏幕打印了 hi 张三，但 x 是 None —— print 不是 return
#
# 默认参数
#   def greet(name, greeting="你好"):
#       return f"{greeting}，{name}"
#   greet("张三")               # 你好，张三
#   greet("张三", "早上好")      # 早上好，张三
#
# 多个返回值（其实是返回一个 tuple，用解包接）
#   def min_max(nums):
#       return min(nums), max(nums)
#   lo, hi = min_max([3, 1, 4])
#
# 作用域
#   x = 1
#   def f():
#       x = 99          # 这是函数里的局部变量，不是外面的 x
#   f()
#   print(x)            # 1 —— 函数里的 x 和外面那个不是一回事
#
# ═══ 6 个任务 ══════════════════════════════════
#
# 任务 1：写 add(a, b) 返回两数之和，调用并打印 add(2, 3)。
# 任务 2：写 is_even(n) 返回 True/False（n 是否为偶数），打印 is_even(4)、is_even(5)。
# 任务 3：写 average(nums) 返回平均值（用 sum/len），打印 average([78, 92, 65])。
# 任务 4：写 classify(score) 返回等级（优秀/良好/及格/不及格），
#         再用 for 循环打印 [78, 92, 65, 88, 100, 55] 里每个人的等级。
# 任务 5：写 greet(name, greeting="你好")，调用两次：一次不给第二个参数、一次给。
# 任务 6：写 min_max(nums) 返回 (最小值, 最大值)，用 lo, hi = min_max([...]) 解包打印。
#
# ═══ 两个必答题（写在注释里）════════════════════
# 1. print 和 return 有什么区别？如果一个函数里只有 print，`x = 函数()` 之后 x 是什么？
#print 是把东西打印到屏幕上，return 是把结果交回给调用者。如果一个函数里只有 print，那么 `x = 函数()` 之后 x 是 None。
# 2. 为什么说函数让代码「能复用」？用你刚写的 classify 举一个例子。
# 函数让代码能复用是因为我们可以把重复的逻辑封装成一个函数，然后在不同的地方调用它，而不需要重新编写相同的代码。例如，classify 函数可以被多次调用，每次传入不同的分数来获取对应的等级，而不需要在每个地方都写一遍判断逻辑。
# ↓↓↓ 从这里开始写 ↓↓↓
#任务一
def add(a,b):
    return a + b
print(add(2,3))
#任务二
def is_even(n):
    return n % 2 == 0
print(is_even(4))
print(is_even(5))
#任务三
def average(nums):
    return round(sum(nums) / len(nums),1)
print(average([78, 92, 65]))
#任务四
def classify(score):
    if score >= 90:
        return "优秀"
    elif score >= 80:
        return "良好"
    elif score >= 60:
        return "及格"
    else:
        return "不及格"
for score in [78, 92, 65, 88, 100, 55]:
    print(classify(score))
#任务五
def greet(name, greeting="你好"):
    return f"{greeting},{name}"
print(greet("张三"))
print(greet("张三", "早上好"))
#任务六
def min_max(nums):
    return min(nums), max(nums)
lo, hi = min_max([3, 1, 4])
print(lo, hi)