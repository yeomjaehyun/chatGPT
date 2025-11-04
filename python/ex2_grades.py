scores = [95, 72, 88, 60, 45]

for score in scores:
    if score >= 90:
        print(score, "점 → A등급")
    elif score >= 80:
        print(score, "점 → B등급")
    elif score >= 70:
        print(score, "점 → C등급")
    elif score >= 60:
        print(score, "점 → D등급")
    else:
        print(score, "점 → F등급")
