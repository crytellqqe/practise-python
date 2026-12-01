raw_order = "Бургер_Картошка_Кола_Бургер"
order = raw_order.split("_")

print("Заказ №1:")
for item in order:
    print(item)
print("")

order = raw_order.replace("Бургер", "Чизбургер").split("_")
print("Клиент передумал и вместо бургеров взял чизбургеры")
print("")

print("Заказ №1:")
for item in order:
    print(item)
print("")

order.append("Наггетсы")
print(f"Клиент добавил в заказ {order[-1]}")
print("")

print("Заказ №1:")
for item in order:
    print(item)
print("")

cheeseburgers = order.count("Чизбургер")
count_order = len(order)
print(f"Всего блюд в заказе - {count_order}. Всего чизбургеров - {cheeseburgers}")
print("")

print("Готовый заказ:")
for i, item in enumerate(order, start=1):
    print(i, item)