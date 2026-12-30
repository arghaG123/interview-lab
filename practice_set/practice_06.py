
class ComplexNumber:

    def __init__(self,i,r):
        self.i = i
        self.r = r

    def __add__(self,c2):
        return ComplexNumber(self.r + c2.r,self.i + c2.i)
    def __mul__(self, c2):
        real_part = (self.r * c2.r) - (self.i + c2.i)
        imaginary_part = (self.r * c2.i) + (self.i * c2.r)

        return ComplexNumber(real_part,imaginary_part) 

    def __str__(self):
        return f"{self.r} + {self.i}i"

com1 = ComplexNumber(3,4)
com2 = ComplexNumber(5,6)
print(com1 + com2)
print(com1 * com2)
