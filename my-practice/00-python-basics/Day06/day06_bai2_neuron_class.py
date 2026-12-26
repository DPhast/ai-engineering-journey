class LinearNeuron:
    def __init__(self, weight: float, bias: float = 0.0) -> None:
        self.weight = weight
        self.bias = bias

    def predict(self, x: float) -> float:
        return self.weight * x + self.bias

    def loss(self, x: float, actual: float) -> float:
        return (self.predict(x) - actual) ** 2


if __name__ == "__main__":
    x = 4.0
    actual = 9.0

    neuron_a = LinearNeuron(weight=1.8, bias=2.0)
    neuron_b = LinearNeuron(weight=2.0, bias=1.0)

    print(
        f"Neuron A (w={neuron_a.weight}, b={neuron_a.bias}) -> "
        f"pred={neuron_a.predict(x):.2f}, loss={neuron_a.loss(x, actual):.4f}"
    )
    print(
        f"Neuron B (w={neuron_b.weight}, b={neuron_b.bias}) -> "
        f"pred={neuron_b.predict(x):.2f}, loss={neuron_b.loss(x, actual):.4f}"
    )
