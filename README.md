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
## 怎么跑（新机器）

python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt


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

### 第 2 周（2026-12-14 ~ 12-18）

现在**不查资料**也能写出：

- 能用 dict/list 统计一批成绩：平均分、最高分是谁、及格率；能按扩展名统计一个文件夹。（`scores_dict.py`）
- 能写出try/except语句，try 后面囊括可能会报错的代码，接着用 except 接住可能出现的异常（`errors.py`）
- 对文件夹中的文件进行批量重命名（`rename_tool.py`）

踩过的坑（写下来防止复发）：

1. **代码中文件路径要写对。** 相对路径是按敲命令时所在的目录计算的，不是按代码文件所在的目录。在 week2/ 里运行能过，在 学习看板/ 里运行就是 FileNotFoundError。所以要用 Path(__file__).parent 把基准固定在脚本所在目录。
2. **处理日志不要写在要处理的文件夹中。** 如果把日志写在文件夹中，每执行一次都会多出一个新的文件。
3. **except 要写具体类型，不能什么都接。**try/except 的正确原则是只捕获自己知道怎么处理的、具体的异常类型（except ValueError），不是“只接一个”。except Exception 的问题也不是“接得太多”，而是会把 NameError 这种自己写错的 bug 也吞掉，就会看到误导性的提示。
4. **迭代器只能读一遍** csv.DictReader、文件对象 f，遍历一次就到末尾；把第二次 for 放在同一个 with 里，它会安静地一次都不执行，因此丢掉了最高分那个人的名字，而且不报错，它属于“静默失败”。

### 第 3 周（2026-12-19 ~ 12-22）

现在**不查资料**也能写出：


- 能写出一个完整的函数（week3/functions_basics.py）
- 能够调用另外一个文件的函数，以及了解模块和包的概念（week3/modules_and_main.py、mylib.py、use_lib.py）
- 能够将一个脚本拆成模块和函数（validators.py + cli.py）
- 能建虚拟环境、装依赖、用 requirements.txt 还原环境（requirements.txt）

踩过的坑（写下来防止复发）：


1. **变量名称不要写Python内置函数名称** 变量名要与内置函数名称区分开，要不然程序出错时很难找到出错点
2. **pip 和 python -m pip 指向不同环境** pip 不等于 venv 的 pip。 终端没激活 .venv 时敲 pip，走的是 PATH 里排在前面的 conda pip（3.12），pip freeze 吐出了 conda base 的 153 个包

### 第 4 周（2026-12-23 ~ 12-26）

现在**不查资料**也能写出：


- 类的规范写法，通过构造对象实例调用类中的属性和方法（`classes_basics.py`）
- 创建git的分支以及git的merge，包括解决合并分支时产生的冲突（`git_practice.md`）
- 构建规范的pytest文件，使用断言测试函数的正确性（`test_classes.py`）

踩过的坑（写下来防止复发）：


1. **方法不加括号**  不加括号返回的是方法对象而不是结果，程序就会报错。
2. **两个测试同名，后一个覆盖前一个** 当测试函数正确性时，测试的名字不要同名，要不然后面的测试会覆盖前面一个测试，测试的完整性被破坏。
3. **顶层直接跑测试代码，import 时会打印一堆** 在被测试的文件中的方法测试代码要写进if __name__ == "__main__":中，否则在测试文件中import该方法时将会打印出原来文件的测试代码，影响测试的直观性。

### 第 5 周（2026-12-27 ~ 12-30）

现在**不查资料**也能写出：


- 能写一个多文件的命令行工具（`file-organizer`）
- 能用 argparse 解析参数（`cli.py`）
- 能写 pytest 覆盖“状态变化”（`test_executor.py`，`test_planner.py`，`test_rules.py`）

踩过的坑（写下来防止复发）：


1. **No module named pytest** pytest 用的不是 .venv 的 python（conda 3.12 / 系统 3.11）且Pylance 报“无法解析导入 pytest”，改法：以后固定用 ..\.venv\Scripts\python.exe -m pytest，或者先激活再敲
2. **failed 没初始化** UnboundLocalError；函数返回值从 2 个变 3 个后，测试和调用方要跟着改，改法：函数开头把计数器都初始化，改返回值时全局搜调用方

### 第 6 周（2026-12-29 ~ 2027-01-02）

现在**不查资料**也能写出：


- 能用 numpy 数组代替 for 循环做批量运算（`numpy_basics.py`）
- 能用 pandas 读表、加列、筛选、分组聚合（`pandas_basics.py`，`pandas_practice.py`）
- 能写滑动窗口/双指针/O(n) 集合解法（`011_container_with_most_water.py`，`049_group_anagrams.py`）

踩过的坑（写下来防止复发）：


1. **requirements.txt 过期** numpy 装了但清单里没有；用 > 重定向还会写成 UTF-16，改法：装完包立刻重新 freeze；用 | Set-Content -Encoding ascii，别用 >
2. **pandas 任务 5 把 value_counts() 当成“按 revenue 排序”** value_counts 是计数，不是排序；还漏了 head(3)，改法：记清 value_counts 是计数，排序用 sort_values(...).head(3)

## 已知问题

- 4 个交互程序在用户输入非数字、或直接回车时都会抛 `ValueError` 崩溃（`temperature.py`、`guess_number.py`、`bmi.py`、`calculator.py`）。第 2 周在 `errors.py` 里练过 `try/except`，但这 4 个程序本身还没回填（待办）。
- `temperature.py` 输入 `37 C`（数字和单位之间有空格）能跑通是**侥幸**：`float()` 本身容忍尾随空格，不是我设计出来的。

## 下一步

- 第 7 周：链表 / 栈与队列 / 递归与二叉树遍历
