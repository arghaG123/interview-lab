import time
users = [
    {"id":1 , "name": "argha"},
    {"id":2 , "name": "rahul"},
    {"id":3 , "name": "puja"},
]

banned_id_list = [2,5,9]
active_user_slow = []
start = time.perf_counter()
for user in users:
    if user["id"] not in banned_id_list:
        active_user_slow.append(user)
time_taken = time.perf_counter() - start
print("Last time : ", round(time_taken ,4), "seconds :",active_user_slow )

active_user_fast = []

banned_id_set = set(banned_id_list)
start = time.perf_counter()
for user in users:
    if user['id'] not in banned_id_set:
        active_user_fast.append(user)
time_taken = time.perf_counter() - start
print("Last time : ", round(time_taken ,4), "seconds :",active_user_fast )

