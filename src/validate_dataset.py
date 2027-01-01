
import os

BASE_DIR = "data/dataset"

for split in ["train", "val"]:

    IMAGE_DIR = os.path.join(BASE_DIR, "images", split)
    LABEL_DIR = os.path.join(BASE_DIR, "labels", split)

    images = [
        file for file in os.listdir(IMAGE_DIR)
        if file.endswith(".jpg")
    ]

    labels = [
        file for file in os.listdir(LABEL_DIR)
        if file.endswith(".txt")
    ]

    print(f"\n{split.upper()} DATASET")
    print("Images:", len(images))
    print("Labels:", len(labels))

    image_names = {
        os.path.splitext(file)[0]
        for file in images
    }

    label_names = {
        os.path.splitext(file)[0]
        for file in labels
    }

    missing_labels = image_names - label_names
    extra_labels = label_names - image_names

    print("Missing labels:", missing_labels)
    print("Extra labels:", extra_labels)

    invalid_labels = []

    for label in labels:
        label_path = os.path.join(LABEL_DIR, label)

        with open(label_path, "r") as file:
            for line_number, line in enumerate(file, start=1):

                values = line.strip().split()

                if len(values) != 5:
                    invalid_labels.append(
                        (label, line_number, "Wrong number of values")
                    )
                    continue

                try:
                    class_id, cx, cy, width, height = map(float, values)
                except ValueError:
                    invalid_labels.append(
                        (label, line_number, "Non-numeric values")
                    )
                    continue

                if class_id not in [0, 1]:
                    invalid_labels.append(
                        (label, line_number, "Invalid class ID")
                    )

                if not (
                    0 <= cx <= 1 and
                    0 <= cy <= 1 and
                    0 < width <= 1 and
                    0 < height <= 1
                ):
                    invalid_labels.append(
                        (label, line_number, "Invalid coordinates")
                    )

    print("Invalid annotations:", invalid_labels)
