def min_max_mean (a, b, c) -> tuple[float, float, float]:
    return (min(a,b,c), max(a,b,c), (a+b+c)/3)

min_num, max_num, mean_num = min_max_mean (2.5, 3.5, 4.5)
print(f"min = {min_num:.2f}\n"
f"max = {max_num:.2f}\n"
f"mean = {mean_num:.2f}\n"
)