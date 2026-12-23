def nomalize (x: float, low: float, high: float) -> float:
    if high == low:
        print(f"Lỗi: high và low bằng nhau: {high} = {low}")
        return
    return ((x-low) / (high - low))

print(f"{nomalize(5,20,10)}")
print(f"{nomalize(5,20,20)}")