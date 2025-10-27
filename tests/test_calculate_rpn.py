import pytest
from src.calculator import calculate_rpn

def test_calculate_rpn_division_by_zero():
    with pytest.raises(ValueError, match="Деление на ноль"):
        calculate_rpn("1/0")

def test_calculate_rpn_floor_division_non_integer():
    with pytest.raises(ValueError, match="Операция // допустима только для целых чисел"):
        calculate_rpn("1.5//2")

def test_calculate_rpn_floor_division_by_zero():
    with pytest.raises(ValueError, match="Целочисленное деление на ноль"):
        calculate_rpn("1//0")

def test_calculate_rpn_modulo_non_integer():
    with pytest.raises(ValueError, match="Операция % допустима только для целых чисел"):
        calculate_rpn("1.5%2")

def test_calculate_rpn_modulo_by_zero():
    with pytest.raises(ValueError, match="Остаток от деления на ноль"):
        calculate_rpn("1%0")

def test_calculate_rpn_insufficient_operands():
    with pytest.raises(ValueError, match="Недостаточно операндов для операции"):
        calculate_rpn("1+")

def test_calculate_rpn_invalid_expression():
    with pytest.raises(ValueError, match="В выражении отсутствуют операторы"):
        calculate_rpn("1 2 3")

def test_calculate_rpn_simple_addition():
    result = calculate_rpn("1+2")
    assert result == 3.0

def test_calculate_rpn_simple_subtraction():
    result = calculate_rpn("5-2")
    assert result == 3.0

def test_calculate_rpn_simple_multiplication():
    result = calculate_rpn("3*4")
    assert result == 12.0

def test_calculate_rpn_simple_division():
    result = calculate_rpn("10/2")
    assert result == 5.0

def test_calculate_rpn_floor_division():
    result = calculate_rpn("7//2")
    assert result == 3.0

def test_calculate_rpn_modulo():
    result = calculate_rpn("7%3")
    assert result == 1.0

def test_calculate_rpn_exponentiation():
    result = calculate_rpn("2**3")
    assert result == 8.0

def test_calculate_rpn_decimal_numbers():
    result = calculate_rpn("1.5+2.5")
    assert result == 4.0

def test_calculate_rpn_complex_expression():
    result = calculate_rpn("(1+2)*3")
    assert result == 9.0

def test_calculate_rpn_nested_parentheses():
    result = calculate_rpn("((1+2)*3)/2")
    assert result == 4.5

def test_calculate_rpn_unary_minus():
    result = calculate_rpn("-5+3")
    assert result == -2.0

def test_calculate_rpn_unary_plus():
    result = calculate_rpn("+2*3")
    assert result == 6.0

def test_calculate_rpn_operator_precedence():
    result = calculate_rpn("2+3*4")
    assert result == 14.0

def test_calculate_rpn_exponentiation_precedence():
    result = calculate_rpn("2**3*4")
    assert result == 32.0

def test_calculate_rpn_mixed_operations():
    result = calculate_rpn("10//3*2+5%3")
    assert result == 8.0

def test_calculate_rpn_large_numbers():
    result = calculate_rpn("1000*1000")
    assert result == 1000000.0

def test_calculate_rpn_zero_operations():
    result = calculate_rpn("0+0")
    assert result == 0.0

def test_calculate_rpn_unary_minus_complex():
    result = calculate_rpn("-(5+3)")
    assert result == -8.0

def test_calculate_rpn_multiple_unary_minus():
    result = calculate_rpn("--5")
    assert result == 5.0

def test_overflow_power():
    with pytest.raises(OverflowError, match="Результат вычисления слишком большой"):
        calculate_rpn("10000**1000000")