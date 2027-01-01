import cv2
import os

VIDEO_PATH = "data/recordings/gameplay.mp4"

timestamps = [5, 15, 25, 35, 45, 55]

os.makedirs("data/test_frames", exist_ok=True)

cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    raise Exception("Could not open video")


for timestamp in timestamps:
    cap.set(cv2.CAP_PROP_POS_MSEC, timestamp * 1000)
    success, frame = cap.read()

    if success:
        output_path = f"data/test_frames/test_{timestamp}.jpg"
        cv2.imwrite(output_path, frame)
        print("Saved:", output_path)
    else:
        print(f"Could not extract frame at {timestamp}s")

cap.release()