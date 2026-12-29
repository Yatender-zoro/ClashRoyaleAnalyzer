from ultralytics import YOLO

model = YOLO("runs/detect/train-2/weights/best.pt")

results = model.predict(
    source="data/test_frames/test.jpg",
    conf=0.25,
    save=True
)