
test_values =[0,"",set(),False,None,[],{},"Hello",[1]]

for test_value in test_values:
    if test_value : 
        print(repr(test_value),"->Trunty")
    else:
        print(repr(test_value) , "->Falsy")


products = [
    {"name":"Keyboard", "price": 1200},
    {"name":"Mouse", "price": 500},
    {"name":"Monitor", "price": 12000}

]

def get_price(item):
    return item['price']

sorted_normal = sorted(products,key=get_price)
print("Sorted (def) :", sorted_normal)
sorted_lamda = sorted(products, key=lambda item: item['price'])
print("Sorted (lamda) :" , sorted_lamda)
