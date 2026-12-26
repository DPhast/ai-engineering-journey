import json
from dataclasses import asdict, dataclass


@dataclass
class TrainConfig:
    model: str
    lr: float = 0.01
    epochs: int = 10


if __name__ == "__main__":
    cfg = TrainConfig(model="linear")
    print("Dataclass:", cfg)

    cfg_dict = asdict(cfg)
    print("asdict:", cfg_dict, type(cfg_dict))
    print("JSON:\n" + json.dumps(cfg_dict, indent=2))
