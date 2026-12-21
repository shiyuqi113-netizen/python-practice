# 第 3 周验收 · 把脚本拆成「函数 + 模块」
#
# 任务：把 020 的括号判断拆成两个文件，主文件只负责输入和输出。
#
# 新文件 1：week3/validators.py
#   把 020 的 is_valid(s) 原样搬过来（逻辑不许改），加上：
#     if __name__ == "__main__":
#         自测 3 组：is_valid("()") / is_valid("(]") / is_valid("([)]")
#         每个 print 出来
#
# 新文件 2：week3/cli.py
#   from validators import is_valid
#   用 input() 读一行括号串，打印「有效」或「无效」。
#   （空输入也算输入：空串是有效的，要能跑通。）
#
# 验收
#   1. 运行 `python validators.py` → 看到 3 组自测输出
#   2. 运行 `python cli.py`，依次输入：
#        {[()]}   → 有效
#        (]       → 无效
#        （直接回车）→ 有效
#   3. 运行 cli.py 时，**不能**看到 validators 的自测输出（说明 if __name__ 生效了）
#
# 提示：cli.py 和 validators.py 放在同一目录，直接 from validators import is_valid 就行。
#
# ↓↓↓ 从这里开始写 ↓↓↓
