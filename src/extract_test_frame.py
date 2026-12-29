import cv2
import os

VIDEO_PATH = "data/recordings/gameplay.mp4"
OUTPUT_PATH = "data/test_frames/test.jpg"

os.makedirs("data/test_frames", exist_ok=True)

cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    raise Exception("Could not open video")

cap.set(cv2.CAP_PROP_POS_MSEC, 30000)

success, frame = cap.read()

if success:
    cv2.imwrite(OUTPUT_PATH, frame)
    print("Test frame saved:", OUTPUT_PATH)
else:
    print("Could not extract frame")

cap.release()