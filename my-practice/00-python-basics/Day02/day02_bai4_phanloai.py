score = 1
for i in range(1, 11):
    if score >= 0.8:
        print(f"Chac chan duong")
    elif score >= 0.5:
        print(f"Nghi ngo duong")
    else:
        print(f"Am")
    score-=0.1