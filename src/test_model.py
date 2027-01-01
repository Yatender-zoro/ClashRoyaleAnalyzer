from ultralytics import YOLO

model_v1 = YOLO("runs/detect/train-2/weights/best.pt")
model_v2 = YOLO("models/best_tower_v2.pt")

image = "data/downloaded_frames/frame_0010.png"

print("Testing V1...")
model_v1.predict(
    source=image,
    conf=0.25,
    save=True,
    name="compare_v1"
)

print("Testing V2...")
model_v2.predict(
    source=image,
    conf=0.25,
    save=True,
    name="compare_v2"
)   