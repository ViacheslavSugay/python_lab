import pytest
from src.calculator import infix_to_rpn

def test_infix_to_rpn_unmatched_closing_parenthesis():
    with pytest.raises(ValueError, match="Непарная закрывающая скобка"):
        infix_to_rpn("1+2)")

def test_infix_to_rpn_unmatched_opening_parenthesis():
    with pytest.raises(ValueError, match="Непарная открывающая скобка"):
        infix_to_rpn("(1+2")

def test_infix_to_rpn_simple_addition():
    result = infix_to_rpn("1+2")
    expected = [1.0, 2.0, '+']
    assert result == expected

def test_infix_to_rpn_operator_precedence():
    result = infix_to_rpn("1+2*3")
    expected = [1.0, 2.0, 3.0, '*', '+']
    assert result == expected

def test_infix_to_rpn_parentheses_change_precedence():
    result = infix_to_rpn("(1+2)*3")
    expected = [1.0, 2.0, '+', 3.0, '*']
    assert result == expected

def test_infix_to_rpn_complex_expression():
    result = infix_to_rpn("3+4*2/(1-5)")
    expected = [3.0, 4.0, 2.0, '*', 1.0, 5.0, '-', '/', '+']
    assert result == expected

def test_infix_to_rpn_unary_minus():
    result = infix_to_rpn("-5+3")
    expected = [0.0, 5.0, '-', 3.0, '+']
    assert result == expected

def test_infix_to_rpn_unary_plus():
    result = infix_to_rpn("+2*3")
    expected = [2.0, 3.0, '*']
    assert result == expected

def test_infix_to_rpn_exponentiation():
    result = infix_to_rpn("2**3")
    expected = [2.0, 3.0, '**']
    assert result == expected

def test_infix_to_rpn_exponentiation_precedence():
    result = infix_to_rpn("2**3*4")
    expected = [2.0, 3.0, '**', 4.0, '*']
    assert result == expected

def test_infix_to_rpn_floor_division():
    result = infix_to_rpn("5//2")
    expected = [5.0, 2.0, '//']
    assert result == expected

def test_infix_to_rpn_modulo():
    result = infix_to_rpn("7%3")
    expected = [7.0, 3.0, '%']
    assert result == expected

def test_infix_to_rpn_multiple_unary_minus():
    result = infix_to_rpn("--5")
    expected = [0.0, 0.0, 5.0, '-', '-']
    assert result == expected

def test_infix_to_rpn_unary_minus_with_parentheses():
    result = infix_to_rpn("-(5+3)")
    expected = [0.0, 5.0, 3.0, '+', '-']
    assert result == expected

def test_infix_to_rpn_unary_minus_after_operator():
    result = infix_to_rpn("2*-3")
    expected = [2.0, 0.0, 3.0, '-', '*']
    assert result == expected

def test_infix_to_rpn_complex_nested_parentheses():
    result = infix_to_rpn("((1+2)*(3-4))/5")
    expected = [1.0, 2.0, '+', 3.0, 4.0, '-', '*', 5.0, '/']
    assert result == expected

def test_infix_to_rpn_right_associative_exponentiation():
    result = infix_to_rpn("2**3**2")
    expected = [2.0, 3.0, '**', 2.0, '**']
    assert result == expected

def test_infix_to_rpn_unary_minus_before_parentheses():
    result = infix_to_rpn("-(2+3)*4")
    expected = [0.0, 2.0, 3.0, '+', 4.0, '*', '-']
    assert result == expected

def test_infix_to_rpn_multiple_operations_same_precedence():
    result = infix_to_rpn("1-2+3-4")
    expected = [1.0, 2.0, '-', 3.0, '+', 4.0, '-']
    assert result == expected

def test_infix_to_rpn_modulo_and_division():
    result = infix_to_rpn("10%3/2")
    expected = [10.0, 3.0, '%', 2.0, '/']
    assert result == expected