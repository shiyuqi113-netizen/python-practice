# 第 3 周 · 第 2 课：模块与包
#
# 目标：把函数放进别的文件里，用 import 拿来用；理解 `if __name__ == "__main__":`。
# 这是你从「一个文件跑完」走向「多文件项目」的第一步——M1 项目就是多文件的。
#
# ═══ 概念 ═══════════════════════════════════════
#
# 一个 .py 文件就是一个「模块」。
# 假设同目录下有个 mylib.py，里面写了 add(a, b)：
#
#   import mylib              # 整体导入，用的时候要带前缀
#   mylib.add(2, 3)
#
#   from mylib import add     # 只导入一个函数，直接用
#   add(2, 3)
#
#   from mylib import add as plus   # 起个别名（名字太长或怕冲突时用）
#   plus(2, 3)
#
# `if __name__ == "__main__":` 是什么
#   · 每个 .py 文件都有一个 __name__ 变量。
#   · 直接运行它时，__name__ 等于 "__main__"。
#   · 被别的文件 import 时，__name__ 等于模块名（比如 "mylib"）。
#   所以写在 if 下面的代码：直接运行时执行，被 import 时不执行。
#   用途：模块底部放"演示/自测"代码，被 import 时不会乱跑。
#
# 包 = 一个文件夹，里面放几个 .py 模块。
#   导入方式：from 包名 import 模块名
#
# ═══ 3 个任务 ══════════════════════════════════
#
# 任务 1：新建 week3/mylib.py，里面写两个函数：
#           add(a, b) 返回和；is_even(n) 返回 True/False。
#         在文件末尾加：
#           if __name__ == "__main__":
#               print(add(2, 3))       # 自测
#
# 任务 2：新建 week3/use_lib.py：
#           from mylib import add, is_even
#           print(add(10, 5))
#           print(is_even(7))
#
# 任务 3：验证「直接运行」和「被 import」的区别：
#           · 在 week3 里运行 mylib.py     → 应该看到 5（自测跑了）
#           · 在 week3 里运行 use_lib.py   → 应该只看到 15 和 False，
#             不应该看到 mylib 自测那句 5
#
# ═══ 必答题（写在注释里）════════════════════════
# 1. 如果把 if __name__ == "__main__": 去掉，直接写 print(add(2, 3))，
#    运行 use_lib.py 时会发生什么？为什么？
#use_lib.py 运行时会打印出 5，因为 mylib.py 被 import 时，所有代码都会执行，包括 print(add(2, 3))，所以会输出 5。
# 2. 为什么多文件项目要用 import，而不是把代码都复制到同一个文件里？
# 这样做可以提高代码的可维护性和可重用性。将功能模块化，便于管理和调试，同时可以在不同的项目中复用相同的代码，避免重复劳动。

# ↓↓↓ 从这里开始写 ↓↓↓
