import pytest
from src.calculator import tokenize

def test_tokenize_empty_expression():
    with pytest.raises(ValueError, match="Пустое выражение"):
        tokenize("")

def test_tokenize_only_spaces():
    with pytest.raises(ValueError, match="Пустое выражение"):
        tokenize("   ")

def test_tokenize_no_operators():
    with pytest.raises(ValueError, match="В выражении отсутствуют операторы"):
        tokenize("123")

def test_tokenize_no_operands():
    with pytest.raises(ValueError, match="В выражении отсутствуют операнды"):
        tokenize("+")

def test_tokenize_no_operands_with_parentheses():
    with pytest.raises(ValueError, match="В выражении отсутствуют операнды"):
        tokenize("()")

def test_tokenize_only_operators():
    with pytest.raises(ValueError, match="В выражении отсутствуют операнды"):
        tokenize("+-*/")

def test_tokenize_only_exponentiation():
    with pytest.raises(ValueError, match="В выражении отсутствуют операнды"):
        tokenize("**")

def test_tokenize_only_floor_division():
    with pytest.raises(ValueError, match="В выражении отсутствуют операнды"):
        tokenize("//")

def test_tokenize_unknown_symbol():
    with pytest.raises(ValueError, match="Неизвестный символ 'a'"):
        tokenize("1+a")

def test_tokenize_multiple_dots_in_number():
    with pytest.raises(ValueError, match="В числе несколько точек: '12.1.3'"):
        tokenize("12.1.3")

def test_tokenize_double_dots():
    with pytest.raises(ValueError, match="В числе несколько точек: '12..7'"):
        tokenize("12..7")

def test_tokenize_starts_with_dot():
    with pytest.raises(ValueError, match="Некорректное дробное число: '.123'"):
        tokenize(".123")

def test_tokenize_ends_with_dot():
    with pytest.raises(ValueError, match="Некорректное дробное число: '123.'"):
        tokenize("123.")

def test_tokenize_simple_expression():
    result = tokenize("1+2")
    expected = [("NUM", 1.0), ("+", None), ("NUM", 2.0)]
    assert result == expected

def test_tokenize_decimal_numbers():
    result = tokenize("2.5+3.14")
    expected = [("NUM", 2.5), ("+", None), ("NUM", 3.14)]
    assert result == expected

def test_tokenize_all_operators():
    result = tokenize("1+2-3*4/5//6%7**8")
    expected = [
        ("NUM", 1.0), ("+", None), ("NUM", 2.0), ("-", None),
        ("NUM", 3.0), ("*", None), ("NUM", 4.0), ("/", None),
        ("NUM", 5.0), ("//", None), ("NUM", 6.0), ("%", None),
        ("NUM", 7.0), ("**", None), ("NUM", 8.0)
    ]
    assert result == expected

def test_tokenize_with_parentheses():
    result = tokenize("(1+2)*3")
    expected = [("(", None), ("NUM", 1.0), ("+", None), ("NUM", 2.0), (")", None), ("*", None), ("NUM", 3.0)]
    assert result == expected

def test_tokenize_spaces_ignored():
    result = tokenize(" 1 + 2 * 3 ")
    expected = [("NUM", 1.0), ("+", None), ("NUM", 2.0), ("*", None), ("NUM", 3.0)]
    assert result == expected

def test_tokenize_exponentiation_operator():
    result = tokenize("2**3")
    expected = [("NUM", 2.0), ("**", None), ("NUM", 3.0)]
    assert result == expected

def test_tokenize_floor_division_operator():
    result = tokenize("5//2")
    expected = [("NUM", 5.0), ("//", None), ("NUM", 2.0)]
    assert result == expected