from shopcore.models import CartItem
from shopcore.pricing import calculate_total



def run():
    print("Starting ShopCore ...")
    print("Testing calculate_total function ...")
    cart = [
        CartItem(name="Item 1", price=10, quantity=2),
    ]

    total = calculate_total(cart)
    print(f"Total price: {total}")



if __name__ == "__main__":
    run()
