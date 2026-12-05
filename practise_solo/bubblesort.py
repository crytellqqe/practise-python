import time

list_n = [1, 5, 4, 2, 3]

n = len(list_n)

for i in range(n - 1):
    for j in range(n - i - 1):
        print(list_n)
        time.sleep(0.3)

        if list_n[j] > list_n[j + 1]:
            list_n[j], list_n[j + 1] = list_n[j + 1], list_n[j]
time.sleep(0.3)
print(list_n)