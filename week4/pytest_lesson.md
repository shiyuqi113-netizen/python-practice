# 第 4 周 · pytest 入门

## 1. 装 pytest

```powershell
cd D:\学习看板\python-practice
.\.venv\Scripts\Activate.ps1
python -m pip install pytest
python -m pytest --version
```

如果慢/超时，加上代理（装 requests 时就是这么通的）：

```powershell
python -m pip install pytest --proxy http://127.0.0.1:7897 --timeout 15
```

装完**记得**：`python -m pip freeze > requirements.txt` 再检查一眼是不是 5 行变成 6 行——别又串到 conda 环境去（上次的坑）。

## 2. 写测试文件

在 `week3/` 下新建 `test_validators.py`：

```python
from validators import is_valid

def test_simple_pairs():
    assert is_valid("()") is True
    assert is_valid("()[]{}") is True

def test_wrong_pairs():
    assert is_valid("(]") is False
    assert is_valid("([)]") is False

def test_empty_string():
    assert is_valid("") is True
```

规则只有两条：

- 文件名以 `test_` 开头，函数名以 `test_` 开头（pytest 靠这个找测试）
- 用 `assert 条件` 判断对错，条件为假测试就失败

## 3. 跑测试

```powershell
cd D:\学习看板\python-practice\week3
python -m pytest -v
```

`-v` 会列出每个测试的名字和 PASSED/FAILED。

## 4. 再加一组：测 mylib

新建 `week3/test_mylib.py`：

```python
from mylib import add, is_even

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

def test_is_even():
    assert is_even(4) is True
    assert is_even(5) is False
```

## 5. 故意改坏一个测试，看失败长什么样

把 `test_add` 里 `== 5` 改成 `== 6`，再跑。看 pytest 怎么报：它是哪个文件哪一行、期望什么、实际是什么。**这比读一堆文档都有用。**

然后改回去。

## 6. 提交

```powershell
cd D:\学习看板\python-practice
git add .
git commit -m "week4: 调试 3 个 bug + pytest 入门（测试 validators/mylib）"
git push
```

注意：`pytest` 会生成 `.pytest_cache/` 目录，它在 `.gitignore` 里吗？**去 `.gitignore` 加一行 `.pytest_cache/`**，不然会被提交。
