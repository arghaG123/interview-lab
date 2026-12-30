# Guess the correct number between 1 and 100

from random import randint

n = randint(1,100)
a = -1
guess = 1

while (a != n):
    a = int(input('Guess the number :'))
    if(n > a):
        print("Please enter a higher number")
        guess += 1
    elif (n<a):
        print("Please enter a lower number")
        guess += 1

print(f"You have guessed correctly the {n} number in {guess} attempts")