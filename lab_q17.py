import tracemalloc
tracemalloc.start()
before = tracemalloc.take_snapshot()

leaky_list = []

for i in range(10000):
    leaky_list.append("x" * 1000)

after =tracemalloc.take_snapshot()
top_diffs = after.compare_to(before,"lineno")
for stat in top_diffs[:3]:
    print(stat)