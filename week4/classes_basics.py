# 第 4 周 · 第 1 课：类与对象
#
# 目标：会用 class 把「数据 + 操作它的方法」打包成一个东西。
# 会用 __init__、方法、self、属性；继承「会用即可，不深究」。
#
# ═══ 概念 ═════════════════════════════════════
#
# 定义
#   class Dog:
#       def __init__(self, name, age):      # 构造方法：创建对象时自动调用
#           self.name = name                # 属性（挂在对象身上）
#           self.age = age
#
#       def bark(self):                     # 方法
#           print(f"{self.name}: 汪汪")
#
# 使用
#   d = Dog("旺财", 3)      # 创建对象（实例）
#   d.name                  # "旺财"
#   d.age                   # 3
#   d.bark()                # 旺财: 汪汪
#
# self 是什么
#   「当前这个对象自己」。d.bark() 等价于 Dog.bark(d)。
#   所以方法里访问自己的属性必须写 self.name，不能直接写 name。
#
# 属性 vs 局部变量
#   self.x = ...  → 挂在对象上，方法结束后还在
#   x = ...       → 只在方法内部有效，方法结束就没了
#
# 继承（会用即可）
#   class Puppy(Dog):
#       def bark(self):        # 重写
#           print("奶声奶气的汪")
#   Puppy 自动拥有 Dog 的属性与方法，还能自己加，或重写。
#
# 什么时候用类
#   当「一堆数据 + 一堆只对这些数据有意义的函数」要绑在一起时。
#   比如 BankAccount：balance 和 deposit/withdraw 是绑死的。
#
# ═══ 6 个任务 ═════════════════════════════════
#
# 任务 1：写 class Student，__init__(self, name, score) 存两个属性；
#         方法 is_pass() 返回是否及格（>= 60）。
#         创建 3 个 Student，遍历打印 名字 / 分数 / 是否及格。
#
# 任务 2：写 class BankAccount：
#         __init__(self, owner, balance=0)
#         deposit(amount)：加钱
#         withdraw(amount)：余额够就扣，不够就打印提示、不动余额
#         打印每次操作后的余额。
#
# 任务 3：写 class Employee(name, salary) 和子类 Manager(name, salary, team_size)。
#         创建两个对象，各打印姓名和薪水；给 Manager 加一个方法 show_team()。
#
# 任务 4：给 Student 加方法 to_dict()，返回 {"name": ..., "score": ...}（一个 dict）。
#         用它把 3 个学生转成 dict，打印到一个列表里。
#
# 任务 5：验证「每个对象是独立的」：
#         s1 = Student("张三", 90); s2 = Student("李四", 50)
#         改 s1.score = 100，打印 s2.score，它应该不受影响。
#
# 任务 6：写 class Song(title, artist, duration)，再写一个播放列表函数，传入 list of Song，
#         打印总时长（把 duration 加起来）。
#
# ═══ 三个必答题（写在注释里）═════════════════
# 1. 方法里为什么要有 self？去掉 self 会报什么错？（可以真的去掉试一下）
#参数self表示当前实例对象本身，可以访问和修改自己实例的方法，去掉self以后Python 会自动把实例对象传进去，参数数量不匹配
# 2. 什么时候用「类」，什么时候用 week2 那种「dict + 函数」？
#使用【类】：数据和操作这份数据的行为（方法）高度绑定；需要封装、继承、多态；要创建多个带有独立状态的对象，需要隐藏内部细节
#使用【dict+函数】：结构简单、轻量，只是一组零散数据，没有复杂行为
# 3. Manager 继承 Employee，为什么说它是 "is-a" 关系？
#Manager（经理）是一种Employee，经理拥有员工全部属性和行为（工号、姓名、领工资），在此基础上额外增加经理特有的能力

# ↓↓↓ 从这里开始写 ↓↓↓
#任务一+任务四+任务五
class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def level(self):
        if self.score >= 60:
            return "及格"
        else:
            return "不及格"
    def to_dict(self):
        return {"name":self.name,"score":self.score}

#任务一测试
# stu1=Student("李四", 50)
# stu2=Student("张三", 90)
# stu3=Student("王五", 70)
# students=[stu1,stu2,stu3]
# for student in students:
#     print(f"{student.name} / {student.score} / {student.level()}")
#任务四测试
# dict_list=[stu.to_dict() for stu in students]
# for item in dict_list:
#     print(item)
#任务五测试
# s1=Student("张三",90)
# s2=Student("李四",50)
# s1.score =100
# print(s2.score)

#任务二
class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.balance=balance
    def deposit(self,amount):
        self.balance +=amount
        print(f"操作后的余额为：{self.balance}")
    def withdraw(self,amount):
        if self.balance >=amount:
            self.balance-=amount
            print(f"操作后的余额为：{self.balance}")
        else:
            print("余额不足")
#任务二测试
# acc = BankAccount("老王", 100)
# acc.deposit(50)
# acc.withdraw(200)
# acc.withdraw(80)

#任务三
class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
class Manager(Employee):
    def __init__(self, name, salary,team_size):
        super().__init__(name, salary)
        self.team_size = team_size
    def show_team(self):
        print(f"管理团队人数为：{self.team_size}")
#任务三测试
# em=Employee("张三",1000)
# print(f"姓名：{em.name},薪水：{em.salary}")
# ma=Manager("李四",5000,20)
# print(f"姓名：{ma.name},薪水：{ma.salary}")
# ma.show_team()

#任务六
class Song:
    def __init__(self,title,artist,duration):
        self.title=title
        self.artist=artist
        self.duration=duration
def cal_duration(song_list):
    total=0
    for song in song_list:
        total+=song.duration
    print(f"播放列表总时长为：{total}")
#任务六测试
# songs = [Song("晴天", "周杰伦", 240),Song("稻香", "周杰伦", 223)]
# cal_duration(songs)

        
