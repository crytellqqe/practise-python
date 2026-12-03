import time

for i in range(24):
    for n in range(60):
        print(f"{i} часов {n} минут")
        time.sleep(0.03)
print("Сутки пройдены!")