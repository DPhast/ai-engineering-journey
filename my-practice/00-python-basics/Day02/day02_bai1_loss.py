loss = 10.0
print(f"Loss ban đầu: {loss}")
i=1
while loss > 0.5 and i <=20:
    loss*=0.7
    print(f"Buoc {i} loss: {loss:.4f}")
    i+=1
    
print(f"Loss ket qua: {loss:.4f}")