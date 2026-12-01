message = "нуб gg изи нуб wp нуб"

message = message.replace("нуб", "***")

words = message.split()

print(f"Зацензурено сообщений: {words.count("***")}")
print("")
print(f"Всего слов в сообщении: {len(words)}")
print("")

words.append("glhf")

print("Все слова из сообщения:")
for i, word in enumerate(words, start=1):
    print(i, word)