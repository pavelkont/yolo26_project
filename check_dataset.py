from pathlib import Path
import yaml

cfg = yaml.safe_load(Path("data.yaml").read_text(encoding="utf-8"))
root = Path(cfg["path"])

for split in ("train", "val", "test"):
    folder = root / cfg[split]
    print(split, folder, folder.exists())