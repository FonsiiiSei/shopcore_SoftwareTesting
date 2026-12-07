import pytest
from shopcore.shipping import calculate_shipping


@pytest.mark.parametrize(
    "total, expected_shipping",
    [
        (0.00, 0.00),
        (0.01, 4.90),
        (49.99, 4.90),
        (50.00, 0.00),
        (50.01, 0.00),
    ],
)
def test_calculate_shipping(total, expected_shipping):
    assert calculate_shipping(total) == pytest.approx(expected_shipping)


def test_calculate_shipping_rejects_negative_total():
    with pytest.raises(ValueError):
        calculate_shipping(-0.01)