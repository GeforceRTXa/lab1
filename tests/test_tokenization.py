import pytest

from src.calculator import Calculator


@pytest.mark.parametrize(
    'exp_with_ans', [
        ["12 1 + 3", ["12", "1", "+", "3"]],
        ["    1    2   +", ["1", "2", "+"]],
        ["(1 2 - ) (1 2 + )", ["(", "1", "2", "-", ")", "(", "1", "2", "+", ")"]],
        ["1212+1212 1.5+.5", ["1212", "+", "1212", "1.5", "+", ".5"]]
    ]
)
def test_tokenize(exp_with_ans):
    calc = Calculator(exp_with_ans[0])
    calc.tokenize()
    assert calc.tokens == exp_with_ans[1]
