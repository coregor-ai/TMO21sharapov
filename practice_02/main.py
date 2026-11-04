def hours_per_project(hours, projects):
    if projects == 0:
        return "На ноль делить нельзя"
    return hours / projects


assert hours_per_project(48, 4) == 12.0
assert hours_per_project(48, 0) == "На ноль делить нельзя"
assert hours_per_project(15, 2) == 7.5


words = ["час", "смена", "совещание"]
print(sorted(words, key=lambda w: len(w)))
