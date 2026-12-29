import cv2,os,csv

FILE_PATH = "data/recordings/gameplay.mp4"
OUTPUT_DIR = "data/sampled_frames"
TIMESTAMP_DIR = "data/sampled_frames/timestamp.csv"
os.makedirs(OUTPUT_DIR, exist_ok=True)


cap = cv2.VideoCapture(FILE_PATH)
if not cap.isOpened():
    raise Exception("Could not open video")

fps = cap.get(cv2.CAP_PROP_FPS)
if fps <= 0:
    raise Exception("Invalid video FPS")
total_frames = cap.get(cv2.CAP_PROP_FRAME_COUNT)

frame_interval = round(fps*3)

frame_number = 0
saved_count = 0

with open(TIMESTAMP_DIR, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["filename", "timestamp"])

    while True:
        success, frame = cap.read()

        if not success:
            break

        if frame_number % frame_interval == 0:
            filename = f"frame_{saved_count:04d}.jpg"
            output_path = os.path.join(OUTPUT_DIR, filename)

            cv2.imwrite(output_path, frame)

            timestamp = frame_number / fps

            writer.writerow([filename, timestamp])

            saved_count += 1

        frame_number += 1

cap.release()
print("Frames saved:", saved_count)
print("Sampling FPS: 5")
print("Timestamp file:", TIMESTAMP_DIR)