from pathlib import Path

root = Path("dataset")

img_dir = root / "images" / "train"
lbl_dir = root / "labels" / "train"

imgs = list(img_dir.glob("*.jpg")) + list(img_dir.glob("*.png"))

missing = 0

for img in imgs:
    label = lbl_dir / (img.stem + ".txt")
    if not label.exists():
        missing += 1

print("missing labels:", missing)