saturday_expenses = [450.5, 1200, 300]
sunday_expenses = [850, 150.5, 2000]

weekend_expenses = saturday_expenses + sunday_expenses
print("Расходы за выходные:")
for expenses in weekend_expenses:
    print(expenses)
print("")

saturday_expenses.append(249.5)
print("Добавил еще один расход за субботу, который забыл")
print("")

sunday_expenses.pop(2)
print("Самая крупная трата в виде 2000 рублей была вернута на карту")
print("")

weekend_expenses = saturday_expenses + sunday_expenses
weekend_expenses_full = sum(weekend_expenses)
print("Общая сумма растрат за выходные:")
print(weekend_expenses_full)
print("")

weekend_expenses.sort()
print("Все затраты по возрастанию:")
for i, expenses in enumerate(weekend_expenses, start=1):
    print(f"{i} покупка:", expenses)
print("")

min_weekend_expenditure = min(weekend_expenses)
max_weekend_expenditure = max(weekend_expenses)
print(f"Самая дешевая покупка: {min_weekend_expenditure}")
print(f"Самая дорогая покупка: {max_weekend_expenditure}")