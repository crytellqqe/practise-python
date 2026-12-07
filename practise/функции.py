def calculate_damage(base_damage, multiplier):
    return base_damage * multiplier

def show_attack(attacker, target, damage):
    print(f"% Log: {attacker} нанес {damage} по {target} %")

def is_killed(attacker, target):
    print(f"% Log: {target} был убит от рук {attacker} %")

nickname = "crytellqqe"

critical_hit = calculate_damage(50, 3)

print("Тебе выпал КРИТ!")
show_attack(nickname, "slime", critical_hit)
print("")

print("Тебе выпал КРИТ!")
show_attack(nickname, "slime", calculate_damage(40,2))
is_killed(nickname, "slime")