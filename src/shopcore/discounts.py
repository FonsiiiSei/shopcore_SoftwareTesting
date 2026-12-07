
def apply_discount(total, code):
    if code == "SAVE10" or code == "save10":
        return total - total * 0.10
    else:
        return total;