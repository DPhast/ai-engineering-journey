def predict_linear (x, weight = 1.8, bias=2.0) -> float:
    return weight * x + bias

def squared_error(predicted, actual) -> float:
    return (predicted - actual) ** 2


y_pred = predict_linear(3)

print(f"{squared_error(y_pred,3)}")