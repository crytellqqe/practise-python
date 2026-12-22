import time

def download(file):
    internet = True
    percentages = 0

    while percentages <= 100:
        print(f"Загрузка {file} выполнена на {percentages}%")
        percentages += 1
        time.sleep(0.05)

        if percentages > 75: # имитация отключения интернета для практики функций
            internet = False

        if not internet:
            print("Нет интернет соединения! Загрузка остановлена.")
            return
    print("Загрузка завершена!")

download("Minecraft")