def decay_loss (start_loss, rate=0.7, target=0.5, max_steps=20) -> tuple[int, float]:
    step = 0
    while start_loss >= target and step < max_steps:
        start_loss *=rate
        step+=1
    return step, start_loss

step, loss = decay_loss(3)
step_v1, loss_v1 = decay_loss(3, 0.9)
print(f"Rate = 0.7\n"
f"So buoc dung: {step}\n"
f"Loss cuoi: {loss:.4f}"
)

print(f"Rate = 0.9\n"
f"So buoc dung: {step_v1}\n"
f"Loss cuoi: {loss_v1:.4f}"
)