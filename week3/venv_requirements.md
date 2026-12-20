# 第 3 周 · venv 与 requirements

`.venv` 你在 12-14 已经建好了。今天把剩下的一半补上：**装包** 和 **依赖清单**。

## 1. 激活环境、看看状态

在 `D:\学习看板\python-practice` 目录：

```powershell
.\.venv\Scripts\Activate.ps1
python --version        # 期望 Python 3.11.9
pip list                # 现在应该只有 pip、setuptools
```

## 2. 装一个第三方包

```powershell
pip install requests
```

如果很慢或超时（国内直连 PyPI 常见），换清华镜像：

```powershell
pip install requests -i https://pypi.tuna.tsinghua.edu.cn/simple
```

装完验证两件事：

```powershell
pip show requests
python -c "import requests; print(requests.__version__)"
```

## 3. 写成依赖清单

```powershell
pip freeze > requirements.txt
type requirements.txt
```

**`requirements.txt` 的作用**：别人 clone 你的仓库后，不需要你口头告诉他"要装 requests"，看这个文件就行。

验证一下清单能用：

```powershell
pip install -r requirements.txt
```

应该看到一堆 `Requirement already satisfied`。

## 4. 写进 README

在 `README.md` 的「怎么跑」里补一段：

```markdown
## 怎么跑（新机器）

python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
```

## 5. 提交

```powershell
cd D:\学习看板\python-practice
git status
git add requirements.txt README.md
git commit -m "week3: venv + requirements.txt"
git push
```

**`.venv/` 不会进 git**——`.gitignore` 里写了。装了很多包也只会在 `requirements.txt` 里留下一行，这就是为什么要有这个文件。
