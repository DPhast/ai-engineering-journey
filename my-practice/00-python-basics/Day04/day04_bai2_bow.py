sentence = "ai hoc ai tu goc den ngon ai"

token = sentence.split()

count = {}

for word in token:
    count[word] = count.get(word,0) + 1

print(count)

only = set(token)
print(f"-tap tu vung duy nhat-\n{only}\ntong so luong tu duy nhat:{len(only)}")
