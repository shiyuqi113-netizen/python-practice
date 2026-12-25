# 第 4 周 · Git 分支与合并

目标：会建分支、在分支上提交、合回 main、遇到冲突能自己解。

## 1. 看现状

```powershell
cd D:\学习看板\python-practice
git status
git log --oneline -3
git branch                 # 列出分支，* 是当前所在
```

## 2. 建分支，改点东西

```powershell
git switch -c practice/branch-demo      # 新建并切过去（git checkout -b 同效）
```

在仓库根目录建一个 `demo.txt`，内容写「分支上加的一行」，然后：

```powershell
git add demo.txt
git commit -m "demo: 在分支上加 demo.txt"
```

## 3. 切回 main，观察

```powershell
git switch main
dir demo.txt               # ← 文件不见了。分支就是"另一条时间线"
git merge practice/branch-demo    # 快进合并
dir demo.txt               # 回来了
git log --oneline --graph
```

## 4. 制造一次冲突，学会解决

```powershell
git switch -c practice/conflict-demo
```

把 `demo.txt` 里那一行改成「分支的修改」，提交：

```powershell
git add demo.txt
git commit -m "demo: 分支改了 demo.txt"
```

切回 main，**把同一行**改成「main 的修改」，提交：

```powershell
git switch main
# 编辑 demo.txt（改同一行）
git add demo.txt
git commit -m "demo: main 改同一行"
git merge practice/conflict-demo   # ← 会报 CONFLICT，正常
```

打开 `demo.txt`，会看到冲突标记：

```
<<<<<<< HEAD
main 的修改
=======
分支的修改
>>>>>>> practice/conflict-demo
```

**把三行标记删掉，留你想要的最终内容**（两个保留、或者合并成一句都行），保存后：

```powershell
git add demo.txt
git commit -m "merge: 解决冲突"
git log --oneline --graph
```

## 5. 清理

```powershell
git branch -d practice/branch-demo practice/conflict-demo
git status
```

（如果提示删不掉，因为还没合并——先想想为什么；确认不要了就 `git branch -D`。）

## 验收

- `git log --oneline --graph` 能看到分叉又合并的线
- 冲突自己解过一次（知道 `<<<<<<<` / `=======` / `>>>>>>>` 是什么）
- 最后在 main 上，`git status` 干净

做完可以删掉 `demo.txt`（`git rm demo.txt` 再 commit）。
