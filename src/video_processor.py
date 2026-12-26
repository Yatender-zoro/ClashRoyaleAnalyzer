import cv2
import os
VIDEO_PATH = "data/recordings/gameplay.mp4"
OUTPUT_DIR = "data/frames"

os.makedirs(OUTPUT_DIR, exist_ok=True)

cap = cv2.VideoCapture(VIDEO_PATH)
if not cap.isOpened():
    raise Exception("Could not open video")

fps = cap.get(cv2.CAP_PROP_FPS)
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

duration = total_frames / fps

print(f"FPS: {fps}")
print(f"Total frames: {total_frames}")
print(f"Resolution: {width}x{height}")
print(f"Duration: {duration:.2f} seconds")

frame_interval = round(fps)

frame_number = 0
saved_count = 0

while True:
    success, frame = cap.read()

    if not success:
        break

    if frame_number % frame_interval == 0:
        output_path = os.path.join(
            OUTPUT_DIR,
            f"frame_{saved_count:04d}.jpg"
        )

        cv2.imwrite(output_path, frame)
        saved_count += 1

    frame_number += 1

cap.release()

print(f"\nExtraction completed!")
print(f"Frames saved: {saved_count}")
