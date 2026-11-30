server_1_votes = ["Mirage", "Inferno", "Mirage", "Dust 2"]
server_2_votes = ["Nuke", "Mirage", "Inferno", "Ancient"]
all_votes = server_1_votes + server_2_votes

print("Голоса за выбор карты:")
for i, votes in enumerate(all_votes, start=1):
    print(f"{i} голос", votes)
print("")

all_votes.append("Inferno")
print(f"Игрок проголосовал за {all_votes[8]}")
print("")

print("Голоса за выбор карты:")
for i, votes in enumerate(all_votes, start=1):
    print(f"{i} голос", votes)
print("")

if "Vertigo" in all_votes == True:
    print("За Vertigo есть голоса")
else:
    print("За Vertigo никто не голосовал")
print("")

votes_mirage = "Mirage" in all_votes
if votes_mirage == True:
    votes_mirage = all_votes.count("Mirage")
    print(f"За Mirage проголосовало {votes_mirage} игроков")
else:
    print("За Mirage никто не голосовал")
print("")

votes_inferno = all_votes.count("Inferno")
print(f"За Inferno проголосовало {votes_inferno} игроков")
print("")

print("1 игрок отключился,")
annulled_votes = all_votes.pop(0)
print(f"Минус 1 голос за {annulled_votes}")
print("")

print("Итоговые голоса за выбор карты:")
for i, votes in enumerate(all_votes, start=1):
    print(f"{i} голос", votes)
print("")

votes_inferno = all_votes.count("Inferno")
votes_mirage = all_votes.count("Mirage")
votes_dust_2 = all_votes.count("Dust 2")
votes_nuke = all_votes.count("Nuke")
votes_ancient = all_votes.count("Ancient")

votes_numeration = []
votes_numeration = [votes_inferno, votes_mirage, votes_dust_2, votes_nuke, votes_ancient]
max_votes = max(votes_numeration)
print(f"Больше всего голосов набрала карта Inferno, и это: {max_votes}")