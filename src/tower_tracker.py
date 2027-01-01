
import cv2
import math
import os
from ultralytics import YOLO


# CONFIGURATION

MODEL_PATH = "models/best_tower_v2.pt"
VIDEO_PATH = "data/recordings/game1.mp4"
OUTPUT_PATH = "runs/tracking_debug.mp4"

TOLERANCE = 0.03
MAX_MISSED_FRAMES = 3
CONFIDENCE = 0.25


model = YOLO(MODEL_PATH)

cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    raise Exception("Could not open video")


def find_matching_tower(
    cx, cy, class_id, tower_positions, matched_towers
):
    nearest_tower = None
    min_distance = float("inf")

    for tower_id, reference in tower_positions.items():

        if reference["class"] != class_id:
            continue

        if tower_id in matched_towers:
            continue

        dx = cx - reference["cx"]
        dy = cy - reference["cy"]

        distance = math.sqrt(dx**2 + dy**2)

        if distance < min_distance:
            min_distance = distance
            nearest_tower = tower_id

    if min_distance <= TOLERANCE:
        return nearest_tower

    return None


# STEP 1: ESTABLISH REFERENCE POSITIONS

success, frame = cap.read()

if not success:
    raise Exception("Could not read first frame")

results = model.predict(
    source=frame,
    conf=CONFIDENCE,
    verbose=False
)

tower_positions = {}

for box in results[0].boxes:

    coordinates = box.xywhn[0].tolist()
    class_id = int(box.cls[0])

    cx, cy, box_width, box_height = coordinates

    if model.names[class_id] == "king_tower":
        tower_id = (
            "enemy_king" if cy < 0.5 else "player_king"
        )
    else:
        side = "enemy" if cy < 0.5 else "player"
        position = "left" if cx < 0.5 else "right"
        tower_id = f"{side}_princess_{position}"

    tower_positions[tower_id] = {
        "class": class_id,
        "cx": cx,
        "cy": cy
    }


print("\nReference Tower Positions:")

for tower_id, data in tower_positions.items():
    print(tower_id, data)


# STEP 2: INITIALIZE TRACKING STATES

missed_frames = {
    tower_id: 0 for tower_id in tower_positions
}

tower_status = {
    tower_id: "alive" for tower_id in tower_positions
}

# Store each tower's most recent bounding box

last_known_boxes = {}


# STEP 3: VIDEO CONFIGURATION

fps = cap.get(cv2.CAP_PROP_FPS)

if fps <= 0:
    raise Exception("Invalid video FPS")

frame_interval = max(1, round(fps))

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

os.makedirs("runs", exist_ok=True)

fourcc = cv2.VideoWriter_fourcc(*"mp4v")

out = cv2.VideoWriter(
    OUTPUT_PATH,
    fourcc,
    fps,
    (width, height)
)

if not out.isOpened():
    raise Exception("Could not create output video")


# Rewind to include the first frame

cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

frame_number = 0

print("\nStarting video tracking...\n")


# STEP 4: PROCESS VIDEO

while True:

    success, frame = cap.read()

    if not success:
        break

    if frame_number % frame_interval == 0:

        results = model.predict(
            source=frame,
            conf=CONFIDENCE,
            verbose=False
        )

        matched_towers = set()
        unmatched_detections = []

        for box in results[0].boxes:

            coordinates = box.xywhn[0].tolist()
            class_id = int(box.cls[0])

            cx, cy, box_width, box_height = coordinates

            tower_id = find_matching_tower(
                cx,
                cy,
                class_id,
                tower_positions,
                matched_towers
            )

            x1, y1, x2, y2 = map(
                int,
                box.xyxy[0].tolist()
            )

            if tower_id is not None:

                matched_towers.add(tower_id)

                # Update the tower's last known position

                last_known_boxes[tower_id] = (
                    x1, y1, x2, y2
                )

            else:

                unmatched_detections.append(
                    (x1, y1, x2, y2)
                )


        # STEP 5: UPDATE TOWER STATES

        timestamp = frame_number / fps

        for tower_id in tower_positions:

            if tower_id in matched_towers:

                missed_frames[tower_id] = 0
                tower_status[tower_id] = "alive"

            else:

                missed_frames[tower_id] += 1

                if missed_frames[tower_id] >= MAX_MISSED_FRAMES:

                    if tower_status[tower_id] != "occluded":

                        print(
                            f"[{timestamp:.1f}s] "
                            f"{tower_id} OCCLUDED"
                        )

                    tower_status[tower_id] = "occluded"


    # STEP 6: DRAW LAST KNOWN TOWER BOXES

    for tower_id, coordinates in last_known_boxes.items():

        x1, y1, x2, y2 = coordinates

        if tower_status[tower_id] == "alive":

            color = (0, 255, 0)
            label = tower_id

        else:

            color = (0, 165, 255)
            label = f"{tower_id} - OCCLUDED"

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            color,
            2
        )

        cv2.putText(
            frame,
            label,
            (x1, max(20, y1 - 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            color,
            2
        )


    # Draw unmatched detections

    for x1, y1, x2, y2 in unmatched_detections if frame_number % frame_interval == 0 else []:

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 165, 255),
            2
        )

        cv2.putText(
            frame,
            "UNMATCHED",
            (x1, max(20, y1 - 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 165, 255),
            2
        )


    # STEP 7: DRAW STATUS PANEL

    panel_y = 30

    cv2.putText(
        frame,
        "TOWER STATUS",
        (10, panel_y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    panel_y += 30

    for tower_id in tower_positions:

        status = tower_status[tower_id]

        color = (
            (0, 255, 0)
            if status == "alive"
            else (0, 165, 255)
        )

        text = f"{tower_id}: {status.upper()}"

        cv2.putText(
            frame,
            text,
            (10, panel_y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.45,
            color,
            1
        )

        panel_y += 22


    out.write(frame)
    frame_number += 1


# STEP 8: RELEASE RESOURCES

cap.release()
out.release()

print("\nVideo tracking completed!")
print(f"Output saved to: {OUTPUT_PATH}")
