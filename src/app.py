def login(username, password):
    if username and password:
        return True
    else:
        return False


def calculate_total(price, quantity):
    return price * quantity
