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
| `week1/calculator.py` | 四则运算计算器 | while True、continue、`:g` 格式化 |

## 怎么跑

```bash
cd week1
python temperature.py
```

## 我学到了什么

<!-- TODO: 每周补一段，写「现在能自己写出什么」，不写「看了什么课」 -->

- 第 1 周（2026-12-10 ~ ）：把「输入 → 计算 → 输出」和「多分支判断」写熟了；五个小程序都能不看教程默写出来。

## 已知问题

<!-- TODO: 第 2 周用 try/except 统一收拾 -->

- 输入非数字（如 `abc`）会抛 `ValueError` 崩溃
- `temperature.py` 的空输入、`guess_number.py` 的非数字输入都没兜底
