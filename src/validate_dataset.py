import os

IMAGE_DIR = "data/sampled_frames"
LABEL_DIR = "data/labels"

images = [
    file for file in os.listdir(IMAGE_DIR)
    if file.endswith(".jpg")
]

labels = [
    file for file in os.listdir(LABEL_DIR)
    if file.endswith(".txt")
]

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

extra_labels = label_names - image_names

print("Extra labels:", extra_labels)

invalid_labels = []

for label in labels:
    label_path = os.path.join(LABEL_DIR, label)

    with open(label_path, "r") as file:
        for line_number, line in enumerate(file, start=1):
            values = line.strip().split()
            class_id = values[0]
            if int(class_id) not in [0, 1]:
                invalid_labels.append((label, line_number, "Invalid class ID"))
            if len(values) != 5:
                invalid_labels.append((label, line_number, "Wrong number of values"))
                continue

            class_id, cx, cy, width, height = map(float, values)

            if not (0 <= cx <= 1 and 0 <= cy <= 1 and
                    0 <= width <= 1 and 0 <= height <= 1):
                invalid_labels.append((label, line_number, "Coordinates out of range"))

print("Invalid annotations:", invalid_labels)