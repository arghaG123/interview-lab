from abc import ABC , abstractmethod

class Paymentgateway(ABC):
    @abstractmethod
    def pay(self,amount):
        pass

class Razorpaygateway(Paymentgateway):
    def pay(self, amount):
        print("Paid amount is :", amount)


class User:
    def __init__(self,name,email):
        self.name = name
        self.email = email

    def __repr__(self):
      return  "User(" + self.name + ", " + self.email + ")"

    @classmethod
    def user_dict(cls,data):
        return cls(data["name"],data["email"])

    @staticmethod
    def is_valid_email(email):
        return "@" in email

gateway = Razorpaygateway()
gateway.pay(500)

user_data = {"name":"Argha Ghosh", "email":"argha@gmail.com"}
user = User.user_dict(user_data)
print(user)
print("Valid email ?",user.is_valid_email(user.email))
