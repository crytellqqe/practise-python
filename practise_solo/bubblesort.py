import time

list_n = [1, 5, 4, 2, 3]
n = len(list_n)

print(f"Список чисел: {list_n}")
time.sleep(0.5)

print("Сортировка началась:")
for i in range(n - 1):
    swapped = False
    for j in range(n - i - 1):
        print(list_n)
        time.sleep(0.3)

        if list_n[j] > list_n[j + 1]:
            list_n[j], list_n[j + 1] = list_n[j + 1], list_n[j]
            swapped = True
    if not swapped:
        break

print(f"Список отсортирован,итоговый список: {list_n}")