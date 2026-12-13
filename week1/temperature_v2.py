# 第 1 周 · 变形题 1：温度转换 v2
#
# 在 temperature.py 的基础上加需求。不许改原文件——新写一个。
#
# 新增需求
#   1. 支持第三种单位 K（开尔文）：K = C + 273.15
#        300K → 26.9C
#        0C   → 273.1K
#   2. 容忍数字和单位之间的空格："37 C"、" 37 c " 都要能跑
#   3. 输出统一保留 1 位小数
#
# 验收（4 条自己跑，一条都不能少）
#   37C   → 98.6F
#   100F  → 37.8C
#   300K  → 26.9C
#   37 C  → 98.6F
#
# 提示（卡 20 分钟再看）
#   · 你原来的解析思路「最后一个字符是单位，前面全是数字」还能用。
#   · 空格在中间怎么办？最省事的办法是把空格全删掉：s.replace(" ", "")
#   · 加第三种单位之后，if / elif 的分支从 2 个变 3 个——顺序还是关键。

# ↓↓↓ 从这里开始写 ↓↓↓
temperature = input("请输入温度（例如 37C、100F、300K）：")
temperature = temperature.replace(" ", "")  # 删除空格
value = float(temperature[:-1])  # 数字部分
unit = temperature[-1].upper()  # 单位部分，转换为大写
if unit == "C":
    fahrenheit = value * 9 / 5 + 32
    kelvin = value + 273.15
    print(f"{value:.1f}C → {fahrenheit:.1f}F, {kelvin:.1f}K")
elif unit == "F":
    celsius = (value - 32) * 5 / 9
    kelvin = celsius + 273.15
    print(f"{value:.1f}F → {celsius:.1f}C, {kelvin:.1f}K")
elif unit == "K":
    celsius = value - 273.15
    fahrenheit = celsius * 9 / 5 + 32
    print(f"{value:.1f}K → {celsius:.1f}C, {fahrenheit:.1f}F")  
else:
    print("不支持的单位，请输入 C、F 或 K。")