def add_bonus(scores_list, bonus):
    for i in range(len(scores_list)):
        scores_list[i] += bonus

    total_score = 0
    for i in scores_list:
        total_score += i

    return total_score

def add_bonus_alternative(scores_list, bonus):
    counter = 0
    while counter < len(scores_list):
        scores_list[counter] += bonus
        counter += 1

    total_score = 0
    for i in range(len(scores_list)):
        total_score += scores_list[i]

    return total_score

scores = [10, 25, 30]

total = add_bonus(scores, 5)
total_alternative = add_bonus_alternative(scores, 5)