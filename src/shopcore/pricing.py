from shopcore.models import CartItem


def calculate_total(items: list[CartItem]) -> float:
    total = 0.0

    for item in items:
        if item.price < 0 or item.quantity < 0:
            raise ValueError(
                f"Preis und Menge dürfen nicht negativ sein (Artikel: {item.name})."
            )

        total += item.price * item.quantity

    return total