Numbers = []
for i in range(1, 101):
    if (i % 3 == 0 or  i % 5  == 0):
        Numbers.append(i)

print(f"Các số chia hết cho 3 hoặc 5: {Numbers}")
print(f"Tong cong co {len(Numbers)} so")
        
    