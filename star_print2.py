'''
n= 5
*    
****   
*******  
********** 
*************
'''

n = int(input("Please enter a number to print: "))
i=1

for i in range(i,n+1):
    print("*"*(3*i-2),end="")
    print("")

