from classes_basics import Student,BankAccount

def test_level():
    stu1 = Student("zhangsan",60)
    stu2 = Student("lisi",59)
    assert stu1.level() == "及格"
    assert stu2.level() == "不及格"

def test_to_dict():
    stu3 = Student("wangwu",90)
    assert stu3.to_dict() == {"name":"wangwu","score":90}

def test_noeffect():
    s1=Student("张三",90)
    s2=Student("李四",50)
    s1.score =100
    assert s2.score == 50

def test_deposit():
    ba = BankAccount("wang",100)
    ba.deposit(50)
    assert ba.balance == 150

def test_withdraw_success():
    ba = BankAccount("li",150)
    ba.withdraw(80)
    assert ba.balance == 70

def test_withdraw_insufficient():
    ba = BankAccount("li",150)
    ba.withdraw(200)
    assert ba.balance == 150

def test_balance():
    ba =BankAccount("li")
    assert ba.balance == 0
    