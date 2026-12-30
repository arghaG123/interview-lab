import sys

def get_number_list(limit):
    numbers = []
    for i in range(limit):
        numbers.append(i)
    return numbers

def get_number_generators(limit):
    for i in range(limit):
        yield i


big_list = get_number_list(100000)
big_gen = get_number_generators(1000000)

print("List size in ram :", sys.getsizeof(big_list))
print("Generator size in ram :", sys.getsizeof(big_gen))

print("Size of first : " , next(big_gen))
print("Size of second : " , next(big_gen))
print("Size of third: " , next(big_gen))