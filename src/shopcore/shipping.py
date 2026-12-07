def calculate_shipping(total: float) -> float:

    if total < 0:
        raise ValueError("Der Warenwert darf nicht negativ sein.")
    if total == 0 or total >= 50:
        return 0.0

    return 4.90