import time

big_list = list(range(100000))
big_set = set(big_list)

start_time = time.perf_counter()

for i in range(5000):
    found = 99999 in big_list

list_time = time.perf_counter() - start_time
print("List time :" , round(list_time,5) , "Seconds")

start_time = time.perf_counter()

for i in range(5000):
    found = 99999 in big_set

set_time = time.perf_counter() - start_time
print("Set time :" , round(set_time ,5) , "Seconds")

