import time

while True:
    for i in range(25):
        for n in range(61):
            print(f"{i} часов {n} минут")
            time.sleep(0.03)
            if n >= 60:
                i += 1