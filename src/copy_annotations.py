import os
import shutil

REFERENCE_LABEL = "data/labels/frame_0000.txt"

with open(REFERENCE_LABEL, "r") as file:
    annotations = file.readlines()

print(annotations)
IMAGE_DIR = "data/sampled_frames"

images = [
    file for file in os.listdir(IMAGE_DIR)
    if file.endswith(".jpg") and file != "frame_0000.jpg"
]

print(images)
for image in images:
    label = os.path.splitext(image)[0] + ".txt"
    print(image, "->", label)

    output_path = os.path.join("data/labels", label)

    with open(output_path, "w") as file:
        file.writelines(annotations)