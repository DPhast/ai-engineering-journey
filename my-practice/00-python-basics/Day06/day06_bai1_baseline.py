from models import CounterModel, Sample


if __name__ == "__main__":
    samples = [
        Sample(text="lich hop 9h sang", label=0),
        Sample(text="nhan qua mien phi ngay", label=1),
        Sample(text="gui ban tai lieu buoi 6", label=0),
        Sample(text="km 99% chi hom nay", label=1),
        Sample(text="xac nhan don hang #102", label=0),
    ]

    model = CounterModel()
    model.fit(samples)

    print("Tan suat nhan (model.counts):", model.counts)
    print("Du doan cho 'tin nhan thu':", model.predict("tin nhan thu"))
