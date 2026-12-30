
def add_bad (item,cart=[]):
    cart.append(item)
    print("Bad memory:",id(cart),"=>",cart)
    return cart

def add_good(item,cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    print("Good memory :",id(cart),"=>",cart)
    return cart

add_bad("Laptop")
add_bad("Mouse")

add_good("laptop")
add_good("mouse")