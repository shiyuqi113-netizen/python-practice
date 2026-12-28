# file-organizer

按扩展名或修改日期整理文件夹的命令行工具，默认预览、加 --apply 才移动。

## 功能
- 按扩展名分类（图片/文档/数据/压缩包/代码/其他）
- 按修改日期分类（年-月）
- 默认预览，加 --apply 才真正移动
- 目标已存在不覆盖；单文件失败不中断
- 日志写到 organizer.log

## 安装
（前提：Python 3.11，项目在 python-practice 仓库里）
```
cd file-organizer
python -m pip install -r ../requirements.txt
```

## 用法
```
python -m organizer <文件夹> [--by extension|date] [--apply]
```

## 示例
预览（默认不改动文件）：

```
$ python -m organizer demo_data
a.jpg  ->  demo_data\图片\a.jpg
b.txt  ->  demo_data\文档\b.txt
notes  ->  demo_data\其他\notes
共 3 个文件
```

真正整理：

```
$ python -m organizer demo_data --apply
完成：移动 3 个，跳过 0 个
```
## 测试
```
python -m pytest
```