scores = [3.5, 8.0, 4.5, 9.2, 6.0, 2.0]

diemDau = [x for x in scores if x >=5.0 ]
print(diemDau)
chuanHoa = [x/10.0 for x in scores ]
print("-Chuan Hoa-\n",
    [f"{x:.2f}" for x in chuanHoa]
)

for idx, x in enumerate(diemDau, start=1):
    print(f"{idx}. {x}")