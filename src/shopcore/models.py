from dataclasses import dataclass


@dataclass
class CartItem:
    name: str
    price: float
    quantity: int

    def __post_init__(self):
        if self.price < 0:
            self.price = 0.0

        if self.quantity < 0:
            self.quantity = 0