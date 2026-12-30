import random
'''
1 for snake
-1 for water
0 for gun
'''

computer = random.choice([1,-1,0])

yourChoice =input("Input your choce :")
yourDict = {"s":1,"w":-1,"g":0}
reverseDict = {1:"s",-1:"w",0:"g"}
you = yourDict[yourChoice]
print(f"Computer choice is :{reverseDict[computer]} , Your choice is :{yourChoice}" )

if (computer == you):
    print ("It's a draw")
else:
    if(you == 1 and computer == -1):
        print("You win")
    elif (you == 1 and computer == 0):
        print("Computer win")
    elif (you == 1 and computer == 0):
        print("Computer win")
    elif (you == -1 and computer == 0):
        print("You win")
    elif (you == -1 and computer == 1):
        print("Computer win")
    elif (you == 0 and computer == -1):
        print("You win")
    elif (you == 0 and computer == 1):
        print("Computer win")
    else :
        print("something went wrong")


