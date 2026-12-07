from shopcore.pricing import calculate_total


def test_calculate_total_with_empty_cart():
    items = []

    assert calculate_total(items) == 0.0