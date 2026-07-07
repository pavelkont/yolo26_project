import random
import shutil
from pathlib import Path

# фиксация seed для воспроизводимости результата разбиения
random.seed(42)

# путь к исходному датасету
DATASET = Path("dataset")

# папки с изображениями и разметкой
IMAGES = DATASET / "images"
LABELS = DATASET / "labels"

# выходные папки с train/val/test
OUT_IMAGES = IMAGES
OUT_LABELS = LABELS

# список разбиений датасета
splits = ["train", "val", "test"]

# создание структуры папок для каждого сплита
for s in splits:
    (OUT_IMAGES / s).mkdir(parents=True, exist_ok=True)
    (OUT_LABELS / s).mkdir(parents=True, exist_ok=True)

# компоновка всех изображения датасета
images = list(IMAGES.glob("*.jpg")) + list(IMAGES.glob("*.png"))

# перемешивание изображений случайным образом
random.shuffle(images)

# вычисление границы разбиения
n = len(images)
train_end = int(n * 0.7)
val_end = int(n * 0.9)

# функция переноса изображения и соответствующей разметки
def move(files, split):
    for img in files:
        label = LABELS / (img.stem + ".txt")

        shutil.move(str(img), str(OUT_IMAGES / split / img.name))
        if label.exists():
            shutil.move(str(label), str(OUT_LABELS / split / label.name))

# заполнение train (70%), val (20%), test (10%)
move(images[:train_end], "train")
move(images[train_end:val_end], "val")
move(images[val_end:], "test")

# вывод количества обработанных изображений
print("DONE:", n)