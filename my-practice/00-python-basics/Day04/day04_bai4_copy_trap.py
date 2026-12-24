a = [1, 2, 3]

b = a

c = a.copy()

b[0] = 99
c[1] = 88
print(f"a = {a}",
f"b = {b}",
f"c = {c}"
)

print(" b = a tuc la ca 2 deu tro den dia chi cua a, con c = a.copy() thi la tao mot ban sao cua a")