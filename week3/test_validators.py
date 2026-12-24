from validators import is_valid

def test_simple_pairs():
    assert is_valid("()") is True
    assert is_valid("()[]{}") is True

def test_wrong_pairs():
    assert is_valid("(]") is False
    assert is_valid("([)]") is False

def test_empty_string():
    assert is_valid("") is True