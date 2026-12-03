chest_log = "зелье;ржавый меч;золото;зелье;ключ;ржавый меч"

chest_log = chest_log.replace("ржавый меч", "стальной меч")

items = chest_log.split(";")

if "золото" in items:
    items.append("алмаз")
    print("Золото найдено! Добавлен Алмаз")
    print("")

print(f"Зелий в инвентаре: {items.count("зелье")}")
print(f"Всего предметов в инвентаре: {len(items)}")
print("")

items.sort()

print("Предметы в инвентаре:")
for i, item in enumerate(items, start=1):
    print(f"{i}.", item.upper())