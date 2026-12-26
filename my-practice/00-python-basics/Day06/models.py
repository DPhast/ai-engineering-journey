from dataclasses import dataclass


@dataclass
class Sample:
    text: str
    label: int


class CounterModel:
    def __init__(self) -> None:
        self.counts: dict[int, int] = {}
        self.majority_label: int | None = None

    def fit(self, samples: list[Sample]) -> None:
        if not samples:
            return
        self.counts = {}  # reset để gọi fit() lại không bị cộng dồn
        for sample in samples:
            self.counts[sample.label] = self.counts.get(sample.label, 0) + 1
        self.majority_label = max(self.counts, key=self.counts.get)

    def predict(self, text: str) -> int | None:
        return self.majority_label


if __name__ == "__main__":
    demo_samples = [
        Sample(text="chao ban", label=0),
        Sample(text="trung thuong ngay", label=1),
        Sample(text="hop du an sang mai", label=0),
    ]
    demo_model = CounterModel()
    demo_model.fit(demo_samples)
    print("counts:", demo_model.counts)
    print("predict:", demo_model.predict("tin nhan moi"))
