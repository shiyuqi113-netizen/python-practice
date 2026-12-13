# python-practice

我的 Python 练习仓库。从 2026-12-10 开始，每天写、每周推。

## 环境

- Python 3.11.9（Windows 11）
- 编辑器：VS Code

## 目录

| 文件 | 做什么 | 用到的东西 |
|---|---|---|
| `week1/temperature.py` | 摄氏 ⇄ 华氏转换 | input、float、切片、if/elif、f-string |
| `week1/guess_number.py` | 猜数字（7 次机会） | while、random、break、while...else |
| `week1/multiplication_table.py` | 打印九九乘法表 | 嵌套 for、range、end |
| `week1/bmi.py` | BMI 计算 + 分级 | 链式比较、elif 链、round、边界值 |
| `week1/calculator.py` | 四则运算计算器 | while True、continue、`:.12g` 格式化 |

## 怎么跑

```bash
cd week1
python temperature.py
```

## 我学到了什么

### 第 1 周（2026-12-10 ~ 12-12）

现在**不查资料**也能写出：

- 完整的「输入 → 计算 → 输出」程序，包含单位解析和异常分支（`temperature.py`）
- 多分支判断：用 `if/elif` 链按顺序排除，每段只判新条件，而不是每段都写全区间（`bmi.py`）
- 三种循环形态：`while` + `break`、嵌套 `for`、`while True` + `continue`（`guess_number.py`、`multiplication_table.py`、`calculator.py`）
- 格式化输出：`:.1f` 控制小数位；`:g` 默认只有 6 位有效数字，要显式写成 `:.12g`

踩过的坑（写下来防止复发）：

1. **需求里给的示例是合同。** 验收要 `98.6F`，我输出 `97.70F`——功能没错，但交付不合格。
2. **浮点数不能用 `==` 比大小。** 1.80m / 59.94kg 的 BMI 实际是 `18.499999999999996`，导致「BMI 显示 18.5，等级却是偏瘦」。修法是先 `round()` 再判断，让**判定用的数和显示的数是同一个数**。
3. **换了实现方式必须重跑边界用例。** 把 `:g` 改成 `:.12g` 之前，七位数会变成 `1.23457e+06`——示例全是个位数，所以没测出来。这叫回归测试。
4. **`while...else` 的 `else` 只在循环自然结束时执行**，被 `break` 打断就跳过。猜数字正是靠这点区分「猜中」和「次数用完」两种退出。
5. **`range(i + 1, ...)` 为什么要 +1。** 第二个数的下标从第一个数的后一个开始，可以避免「第二个数与第一个数相同、加起来正好等于 target」这种错误结果被加进 `result` 列表，也可以避免 `[i, j]` 与 `[j, i]` 重复出现。
6. **多输出一组换算为什么算 scope creep。** 需求只要求我换算成另一种单位，而我多输出了另外一组换算，这属于 scope creep（范围蔓延）。想加需求外的功能，先说一句问。
7. **`sum = 10` 为什么是雷。** `sum` 是 Python 的内置函数，一个变量覆盖了内置函数的名字，之后任何地方调用 `sum(...)` 都会得到 `TypeError: 'int' object is not callable`，这就是遮蔽。

## 已知问题

- 4 个交互程序在用户输入非数字、或直接回车时都会抛 `ValueError` 崩溃（`temperature.py`、`guess_number.py`、`bmi.py`、`calculator.py`）。第 2 周用 `try/except` 统一处理。
- `temperature.py` 输入 `37 C`（数字和单位之间有空格）能跑通是**侥幸**：`float()` 本身容忍尾随空格，不是我设计出来的。

## 下一步

- 第 2 周：`list` / `dict` / 文件读写 / `try/except`
