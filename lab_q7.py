
def wallet_balance(raw_amount,balance):
    try:
        amount = int(raw_amount)
    except ValueError : 
        print("Please enter a correct value")
        return False
    else:
        if amount > balance :
            print ("Amount can not be greter than available balance")
            return False
        remaining_balace = balance - amount
        print("Your remaining balace is :", remaining_balace)
    finally : 
        print("__Log saved__")



wallet_balance(200,1000)
wallet_balance("abc",1000)
wallet_balance(5000,1000)
