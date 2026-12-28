# M1 项目 · 命令行文件整理器（第 5 周，12-27 ~ 12-30）

> M1 检查点原定 2027-02 底，现在提前到 2026-12-30。
> 验收标准（路线图原文）：**独立从零写 200 行 Python 工具并发布**——多文件、有测试、有文档。

## 要做什么

一个命令行工具：扫描一个文件夹，把文件**按规则**移动进子文件夹。

```
# 预览（不动文件）
python -m organizer "D:\下载" --by extension

# 真的移动
python -m organizer "D:\下载" --by extension --apply

# 按修改日期分（2026-12 这样建子文件夹）
python -m organizer "D:\下载" --by date --apply
```

## 功能清单（v1.0 必须全部有）

1. **按扩展名分类**：图片 / 文档 / 数据 / 压缩包 / 代码 / 其他，自带映射表
2. **按修改日期分类**：按 `年-月` 建子文件夹（如 `2026-12`）
3. **默认 dry-run**：只打印计划，不动文件；加 `--apply` 才真移动
4. **不覆盖**：目标已存在就跳过并计数
5. **日志**：用 `logging` 写到文件，记录时间/动作/结果
6. **命令行参数**（`argparse`）：目录、`--by extension|date`、`--apply`
7. **错误处理**：目录不存在 → 友好提示不崩；单个文件移动失败 → 记下来继续
8. **测试**：至少 8 个 pytest，覆盖 分类判断 / 计划生成 / 不覆盖 / 空目录
9. **README**：功能、安装、用法、示例（命令行输出）

## 目录结构（至少 3 个 .py，这是硬要求）

```
file-organizer/
├─ organizer/
│   ├─ __init__.py
│   ├─ cli.py        # argparse 入口
│   ├─ rules.py      # 分类规则（扩展名 → 类别）
│   ├─ planner.py    # 扫描 + 生成计划（dry-run 的输出）
│   └─ executor.py   # 执行移动 + 日志
├─ tests/
│   ├─ test_rules.py
│   ├─ test_planner.py
│   └─ test_executor.py
└─ README.md
```

## 四天怎么排

| 日期 | 目标 |
|---|---|
| **12-27 周日** | 复盘 + 定规则表 + 写 `rules.py` 和它的测试 + CLI 参数草稿 |
| 12-28 周一 | `planner.py`（扫描 + 计划）+ 测试；dry-run 能打印出正确的计划 |
| 12-29 周二 | `executor.py`（移动 + logging + 跳过已有）+ 测试 |
| 12-30 周三 | 用 10 个真实文件端到端验收 + 写完 README + 打 tag `v1.0` + 第 5 周复盘 |

## 你今天要学的唯一新东西：argparse

```python
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("folder", help="要整理的文件夹")
parser.add_argument("--by", choices=["extension", "date"], default="extension")
parser.add_argument("--apply", action="store_true")   # 不传就是 False

args = parser.parse_args()
print(args.folder, args.by, args.apply)
```

用 `python -m organizer "D:\路径" --by date` 跑它，看 `args` 里有什么。
`action="store_true"` 的意思是：`--apply` 一出现就是 `True`，不出现是 `False`——正好做 dry-run 开关。

运行方式：在 `python-practice\file-organizer\` 目录下 `python -m organizer ...`。
需要 `organizer/__init__.py` 存在（空文件也行），否则 `-m organizer` 找不到包。

## 提交要求

- 项目在 `python-practice/file-organizer/` 下，作为这个仓库的一部分
- 全部测试通过（`python -m pytest`，用 `.venv` 的 python）
- 最后 `git tag v1.0`（第 4 周学的 tag 是给 commit 打标签，不是分支）
- **不要**在 `file-organizer/` 里再 `git init`（它是 `python-practice` 仓库的一部分）

## 每天的自检

- [ ] 今天写的代码能跑
- [ ] 今天写的测试全绿（用 venv 的 python 跑）
- [ ] 有 commit，message 说清做了什么
