# 第 4 周验收 · 给类写测试

对象：`week4/classes_basics.py` 里的 `Student` 和 `BankAccount`。
**import 它们，不要复制类。** 测试要测的是那两个类本身。

新建 `week4/test_classes.py`，至少 6 个测试：

1. `Student` 及格（60 分）— 用 `is_pass()`
2. `Student` 不及格（59 分）
3. `Student.to_dict()` 返回 `{"name": ..., "score": ...}`
4. 两个 `Student` 互不影响：改 `s1.score`，`s2.score` 不变
5. `BankAccount.deposit()`：100 存 50 → 150
6. `BankAccount.withdraw()`：
   - 余额够：150 取 80 → 70
   - 余额不够：150 取 200 → 余额仍是 150（边界）

写法参考（`test_validators.py` 那套）：

```python
from classes_basics import Student, BankAccount

def test_xxx():
    ...
    assert ...
```

运行：

```powershell
cd D:\学习看板\python-practice\week4
..\.venv\Scripts\python.exe -m pytest -v
```

## 三个要求

1. **测试名要说明测什么**：`test_withdraw_insufficient` 比 `test1` 好一百倍。
2. 故意把一条断言写错（比如期望 151 而不是 150），跑一遍看红色失败；**看它怎么报错**，再改回来。
3. 全部通过后，`git add . && git commit -m "week4 验收: 给 Student/BankAccount 写测试"`。

> 注意：import `classes_basics` 时，它顶层的测试代码也会跑（会打印一堆）。pytest 会捕获这些打印，不影响结果——但这也提示你：**以后真正的模块，顶层别放会打印的测试代码，放 `if __name__ == "__main__":` 里**（week3 学过）。
