import time

list = [3, 5, 2, 4, 1]

n = len(list)

for i in range(n - 1):
    for j in range(n - 1):
        if list[j] > list[j + 1]:
            list[j], list[j + 1] = list[j + 1], list[j]
    print(list)
    time.sleep(0.05)