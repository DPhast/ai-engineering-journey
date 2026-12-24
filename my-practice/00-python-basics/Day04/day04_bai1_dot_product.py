weights = [0.2, 0.5, -0.3]
inputs = [1.0, 2.0, 3.0]
output1 = 0.0
for w, x in zip(weights, inputs, strict = True):
    output1+=+w*x
print(f"Zip -> output: {output1:.2f}")

output2 = sum(w*x for w, x in zip(weights, inputs))

print(f"Comprehension -> output: {output2:.2f}")
