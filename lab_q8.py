
def log_order(order_id,*items,**details):
    print("Order id :", order_id)
    print("items :" , items)
    print("Details :", details)

def price_calculation(tax_rate):
    def calculate(price):
        total = price + (price * tax_rate)
        return total
    return calculate

if __name__ == "__main__":
    log_order(101,"Laptop","Mouse",city="kolkata",paid=True)

    gst_price = price_calculation(0.18)
    print("Total with gst 18% :" , gst_price(1000))