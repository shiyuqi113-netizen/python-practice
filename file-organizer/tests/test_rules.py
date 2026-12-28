from organizer.rules import category_for

def test_image():
    assert category_for("a.jpg") == "图片"
    assert category_for("b.JPG") == "图片"

def test_data():
    assert category_for("data.CSV") == "数据"
def test_file():
    assert category_for("file.MD") == "文档"
def test_else():
    assert category_for("c.xyz") == "其他"
    assert category_for("notes") == "其他"