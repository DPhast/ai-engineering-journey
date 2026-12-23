numbers = [2, 3, 4, 5, 6, 7, 8, 9]

for i in range(len(numbers)):
    print(f"Bang cuu chuong {numbers[i]}\n")
    for j in range (1, 10):
        print(f"{numbers[i]} x {j} = {numbers[i] * j}\n")
    print()