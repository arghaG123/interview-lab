
numbers = [1,2,3,4,5,6]
even_squre = []

for n in numbers:
    if n % 2 == 0:
        even_squre.append(n * n)
print("Normal loop is :" ,even_squre)

even_squre_short = [n * n for n in numbers if n%2 == 0]
print("Comprehension loop is :" , even_squre_short)

fruits = ["Apple", "Banana", "Lemon"]

for index,fruit in enumerate(fruits) :
    print("Index :", index , ",Fruit :", fruit)

names = ["Argha", "Anisha"]
scores = [93,85]

for name,score in zip(names,scores):
    print(name , " scores ",score)
