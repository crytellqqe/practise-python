maps = ["Inferno", "Mirage", "Dust 2", "Nuke", "Ancient"]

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

if "Vertigo" in all_votes:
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


best_map = ""
votes_maps = []

for map_name in maps:
    votes = all_votes.count(map_name)
    votes_maps.append(votes)
max_votes = max(votes_maps)

for map_name in maps:
    votes = all_votes.count(map_name)
    if votes >= max_votes:
        best_map = map

print(f"Больше всего голосов набрала карта {best_map}, и это: {max_votes}")