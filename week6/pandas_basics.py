# 第 6 周 · pandas 入门
#
# 目标：用 DataFrame 读表格、筛行、算列、分组聚合。
# 这是第 2 周用 csv 模块手工做的那套事的「正式版」。
#
# 先装（在 python-practice 目录）：
#   .\.venv\Scripts\python.exe -m pip install pandas
# 超时加 --proxy http://127.0.0.1:7897 --timeout 15
# 装完更新清单：
#   .\.venv\Scripts\python.exe -m pip freeze | Set-Content -Encoding ascii requirements.txt
#
# 数据：week6/data/sales.csv（12 行：date, product, region, units, price）
#
# ═══ 概念 ═════════════════════════════════════════
#
# import pandas as pd
# df = pd.read_csv("data/sales.csv")
#
# 看数据
#   df.head()            # 前 5 行
#   df.shape             # (12, 5)
#   df.columns           # 列名
#   df["product"]        # 取一列 → Series
#   df[["product", "units"]]   # 取多列 → DataFrame（注意双框）
#
# 新增一列（向量化，和 numpy 一样不用 for）
#   df["revenue"] = df["units"] * df["price"]
#
# 筛选：条件写在方括号里
#   df[df["region"] == "华东"]
#   df[(df["units"] > 10) & (df["price"] > 1000)]
#   df[df["product"].isin(["笔记本", "显示器"])]
#
# 聚合
#   df["units"].sum() / df["revenue"].mean()
#   df.groupby("region")["revenue"].sum()        # 每个地区总收入
#   df.groupby("product").agg(units=("units", "sum"), revenue=("revenue", "sum"))
#   df["product"].value_counts()
#
# 排序
#   df.sort_values("revenue", ascending=False)
#
# ═══ 6 个任务 ═══════════════════════════════════
#
# 任务 1：读 data/sales.csv，打印 head()、shape、columns。
#         注意：这个文件在 file-organizer 那一级下面没有——从 week6 目录运行它，
#         "data/sales.csv" 才能找到；或者用 Path(__file__).parent / "data" / "sales.csv"。
#
# 任务 2：加一列 revenue = units * price，打印前 3 行。
#
# 任务 3：筛选出 region == "华东" 的行，打印 product 和 revenue 两列。
#
# 任务 4：按 region 分组，算每个地区的总 revenue；再按 product 分组，算每个产品的总 units。
#
# 任务 5：按 revenue 降序排，打印前 3 行；再打印 product 的 value_counts()。
#
# 任务 6：用布尔条件筛出「units >= 30 且 region != 华北」的行，打印。
#
# ═══ 两个必答题（写在注释里）══════════════════════
# 1. pandas 的 Series 和 numpy 的一维数组有什么一样的地方？（至少两点）
#都可以存放一组同类型数值，支持向量化运算（批量加减乘除，不用写循环）;都支持切片、索引取值，也可以用类似的方式做筛选、统计（sum、mean、max 等）
# 2. 第 2 周用 csv 模块手工做了「平均分/最高分的人」，现在用 pandas 要几行？
#    哪一种更适合「一次性分析」，哪一种更适合「写进工具」？
#一般 3～4 行*就能完成，pandas适合一次性分析，csv模块手写适合写进工具


# ↓↓↓ 从这里开始写 ↓↓↓
import pandas as pd
from pathlib import Path

#任务一
df = pd.read_csv(Path(__file__).parent/"data"/"sales.csv")
print(df.head())
print(df.shape)
print(df.columns)
#任务二
df["revenue"] = df["units"] * df["price"]
print(df.head(3))
#任务三
east = df[df["region"] == "华东"]
print(east[["product", "revenue"]])
#任务四
revenue_sum = df.groupby("region")["revenue"].sum()
print(revenue_sum)
product_units = df.groupby("product")["units"].sum()
print(product_units)
#任务五
sort_df = df.sort_values("revenue",ascending=False)
print(sort_df.head(3))
print(sort_df["product"].value_counts())
#任务六
condition_df = df[(df["units"] >= 30) & (df["region"] != "华北")]
print(condition_df)