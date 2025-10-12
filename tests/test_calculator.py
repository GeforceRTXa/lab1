import pytest

from src.calculator import Calculator

@pytest.mark.parametrize(
    "expr_with_ans", [
        ["0 1 +", 1],
        ["2 3 *", 6],
        ["3.5 1.5 $", 2],
        ["5 2.5 ^", 55.9],
        ["4.9 2 %", 0.9],
        ["5 ~", -5],
        ["5 ~ ~ ~ ~ ~ ~", 5],
        ["0 2 -", -2],
        ["1 2 /", 0.5],
        ["( ( 52 3 * ) 3 -) ( 267 5 * ) +", 1488],
        ["( 3 4 + ) ( 5 2 - ) * (10 3 $ 5 2 / +) ~ *", -115.5],
        ["2 ~ 2 ^", 4],
        ["0 2 %", 0],
        ["(((1 2 +) 2 +) 2 +)", 7],
        ["20.1", 20.1]
    ]
)
def test_calculator_values(expr_with_ans):
    calc = Calculator(expr_with_ans[0])
    calc.tokenize()
    calc.evaluate()
    assert calc.value == expr_with_ans[1]
@pytest.mark.parametrize(
    "expr_with_exceptions", [
        ["0 0 ^", ValueError],
        ["0 1 ~ ^", ValueError],
        ["10 10000 ^", OverflowError],
        ["1" * 10000, OverflowError],
        ["1 0 /", ZeroDivisionError],
        ["1 0 %", ZeroDivisionError],
        ["1 0 $", ZeroDivisionError],
        ["1 0 0", SyntaxError],
        ["( ( (1 2 +) 2 +)+)", SyntaxError],
        [")(1 2 +", SyntaxError],
        ["(1 2) +", SyntaxError],
        ["asd", SyntaxError],
    ]
)
def test_calculator_exception(expr_with_exceptions):
    with pytest.raises(expr_with_exceptions[1]):
        calc = Calculator(expr_with_exceptions[0])
        calc.tokenize()
        calc.evaluate()
