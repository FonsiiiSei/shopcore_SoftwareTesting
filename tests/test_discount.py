import pytest
from shopcore.discounts import apply_discount


@pytest.mark.parametrize(
    "total, expected",
    [
        (100, 90),
        (50, 45),
        (12.50, 11.25),
        (0, 0),
    ],
)
def test_apply_discount_save10(total, expected):
    assert apply_discount(total, "SAVE10") == pytest.approx(expected)
    
@pytest.mark.parametrize("code", ["FALSCH", "SAVE999"])
def test_apply_discount_keeps_total_for_unknown_code(code):
    assert apply_discount(100, code) == 100