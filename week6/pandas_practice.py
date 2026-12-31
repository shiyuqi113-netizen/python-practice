# 第 6 周 · pandas 实践：成绩分析
#
# 数据：data/scores_full.csv（12 个学生：name, class, math, chinese, english）
# 目标：用 pandas 在几十行里答出第 2 周用 100 行代码才答出的问题。
#
# ═══ 6 个任务 ═══════════════════════════════════
#
# 任务 1：读 data/scores_full.csv，打印 shape、columns、head(3)。
#
# 任务 2：加两列：
#           total = math + chinese + english
#           avg   = total / 3（用 .round(2) 保留两位）
#         打印前 5 行的 name、total、avg。
#
# 任务 3：按班级（class）分组，打印每个班的：
#           人数（size）、平均 total（mean）
#         提示：df.groupby("class").agg(人数=("name","count"), 平均总分=("total","mean"))
#
# 任务 4：按 total 降序排，打印前 3 名（name、class、total）。
#
# 任务 5：筛选 avg >= 85 的学生，打印 name 和 avg。
#
# 任务 6：打印每个班总分最高的学生（name、class、total）。
#         提示：df.loc[df.groupby("class")["total"].idxmax()]
#         这题用到了「groupby 之后取每组的最大行」，第一次见，卡 15 分钟再看提示。
#
# ═══ 两个必答题（写在注释里）══════════════════════
# 1. 第 2 周你用 csv + dict 做「平均分、最高分的人」写了几十行；
#    现在 pandas 做同样的事，大概几行？说一个具体的对比。
#    一般 3～4 行就能完成
# 2. 什么时候你会选 pandas，什么时候会选「csv + 自己写函数」？
#    （提示：想想 file-organizer 那种工具里，用 pandas 合不合适）
#    pandas适合一次性分析，csv模块手写适合写进工具
# ↓↓↓ 从这里开始写 ↓↓↓
import pandas as pd
from pathlib import Path
#任务一
df = pd.read_csv(Path(__file__).parent / "data" / "scores_full.csv")
print(df.shape)
print(df.columns)
print(df.head(3))
#任务二
df["total"] = df["math"] + df["chinese"] + df["english"]
df["avg"] = (df["total"] / 3).round(2)
print(df[["name", "total", "avg"]].head(5))
#任务三
df_class = df.groupby("class").agg(人数=("name","count"),平均总分=("total", "mean"))
print(df_class)
#任务四
df_sort = df.sort_values("total",ascending=False)
print(df_sort[["name", "class", "total"]].head(3))
#任务五
df_avg = df[df["avg"] >= 85]
print(df_avg[["name", "avg"]])
#任务六
df_max = df.loc[df.groupby("class")["total"].idxmax()]
print(df_max)
