import os
import random
import shutil

IMAGE_DIR = "data/sampled_frames"
LABEL_DIR = "data/labels"

BASE_DIR = "data/dataset"

TRAIN_RATIO = 0.8

labels = [
    file for file in os.listdir(LABEL_DIR)
    if file.endswith(".txt")
]

images = [
    os.path.splitext(file)[0] + ".jpg"
    for file in labels
]
images.sort()

# random.seed(42)
# random.shuffle(images)

split_index = int(len(images) * TRAIN_RATIO)

train_images = images[:split_index]
val_images = images[split_index:]

for split in ["train", "val"]:
    os.makedirs(f"{BASE_DIR}/images/{split}", exist_ok=True)
    os.makedirs(f"{BASE_DIR}/labels/{split}", exist_ok=True)

for split, split_images in [
    ("train", train_images),
    ("val", val_images)
]:
    for image in split_images:
        label = os.path.splitext(image)[0] + ".txt"

        shutil.copy(
            os.path.join(IMAGE_DIR, image),
            os.path.join(BASE_DIR, "images", split, image)
        )

        shutil.copy(
            os.path.join(LABEL_DIR, label),
            os.path.join(BASE_DIR, "labels", split, label)
        )
print("Dataset preparation complete!")
print("Training images:", len(train_images))
print("Validation images:", len(val_images))