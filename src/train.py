from ultralytics import YOLO

model = YOLO("yolo11n.pt")
model.train(
    data="data/dataset/data.yaml",
    epochs=50,
    imgsz=640,
    batch=4,
    device="cpu",
    name="tower_detection_v2"
)
