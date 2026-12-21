from validators import is_valid

s =input("请输入括号字符串：")
print("有效" if is_valid(s) else "无效")