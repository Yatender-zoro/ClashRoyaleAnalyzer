
import cv2
import os

IMAGE_PATH = "data/downloaded_frames/frame_0009.jpg"
LABEL_DIR = "data/downloaded_labels"

os.makedirs(LABEL_DIR, exist_ok=True)

image = cv2.imread(IMAGE_PATH)

if image is None:
    raise Exception("Could not load image")

# Preserve original image
original_image = image.copy()

original_height, original_width = image.shape[:2]

# Resize while preserving aspect ratio
max_width = 500
max_height = 800
selected_box = None

scale = min(
    max_width / original_width,
    max_height / original_height
)

display_width = int(original_width * scale)
display_height = int(original_height * scale)

image = cv2.resize(original_image, (display_width, display_height))

# Coordinate conversion factors
scale_x = original_width / display_width
scale_y = original_height / display_height


start_point = None
current_point = None
boxes = []
def load_annotations():
    global boxes

    filename = os.path.splitext(os.path.basename(IMAGE_PATH))[0]
    label_path = os.path.join(LABEL_DIR, filename + ".txt")

    if not os.path.exists(label_path):
        return

    with open(label_path, "r") as file:
        for line in file:
            class_id, cx, cy, w, h = line.strip().split()

            class_id = int(class_id)
            cx = float(cx) * original_width
            cy = float(cy) * original_height
            w = float(w) * original_width
            h = float(h) * original_height

            x1 = int((cx - w / 2) / scale_x)
            y1 = int((cy - h / 2) / scale_y)
            x2 = int((cx + w / 2) / scale_x)
            y2 = int((cy + h / 2) / scale_y)

            boxes.append(((x1, y1), (x2, y2), class_id))
current_class = 1

load_annotations()
def redraw():
    temp_image = image.copy()

    for i, (start, end, class_id) in enumerate(boxes):
        color = (0, 0, 255) if i == selected_box else (0, 255, 0)

        cv2.rectangle(temp_image, start, end, color, 2)

        label = "King Tower" if class_id == 0 else "Princess Tower"
        cv2.putText(
            temp_image,
            label,
            (start[0], max(15, start[1] - 5)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.4,
            (0, 255, 0),
            1
        )

    if start_point is not None and current_point is not None:
        cv2.rectangle(
            temp_image,
            start_point,
            current_point,
            (0, 255, 192),
            2
        )

    cv2.imshow("Annotator", temp_image)


def save_annotations():
    filename = os.path.splitext(os.path.basename(IMAGE_PATH))[0]
    output_path = os.path.join(LABEL_DIR, filename + ".txt")

    with open(output_path, "w") as file:
        for start, end, class_id in boxes:

            x1, y1 = start
            x2, y2 = end

            # Ensure coordinates are ordered
            x_min, x_max = sorted((x1, x2))
            y_min, y_max = sorted((y1, y2))

            # Convert display coordinates to original coordinates
            real_x1 = x_min * scale_x
            real_y1 = y_min * scale_y
            real_x2 = x_max * scale_x
            real_y2 = y_max * scale_y

            # YOLO normalized coordinates
            cx = ((real_x1 + real_x2) / 2) / original_width
            cy = ((real_y1 + real_y2) / 2) / original_height

            width = (real_x2 - real_x1) / original_width
            height = (real_y2 - real_y1) / original_height

            file.write(
                f"{class_id} {cx:.6f} {cy:.6f} "
                f"{width:.6f} {height:.6f}\n"
            )

    print(f"Saved {len(boxes)} annotations to {output_path}")

def find_box(x, y):
    for i, (start, end, class_id) in enumerate(boxes):
        x1, y1 = start
        x2, y2 = end

        if x1 <= x <= x2 and y1 <= y <= y2:
            return i

    return None

def mouse_callback(event, x, y, flags, param):
    global start_point, current_point,selected_box

    if event == cv2.EVENT_LBUTTONDOWN:
        if start_point is None:
            selected_box = find_box(x, y)

            if selected_box is not None:
                redraw()
                return

            start_point = (x, y)
            current_point = (x, y)

        else:
            boxes.append((start_point, (x, y), current_class))
            start_point = None
            current_point = None

        redraw()

    elif event == cv2.EVENT_MOUSEMOVE:

        if start_point is not None:
            current_point = (x, y)
            redraw()
    


cv2.namedWindow("Annotator", cv2.WINDOW_AUTOSIZE)
cv2.setMouseCallback("Annotator", mouse_callback)

redraw()

while True:
    key = cv2.waitKey(1) & 0xFF

    if key == ord('1'):
        current_class = 0
        print("Selected: King Tower")

    elif key == ord('2'):
        current_class = 1
        print("Selected: Princess Tower")

    elif key == ord('u'):
        if boxes:
            boxes.pop()
            start_point = None
            current_point = None
            redraw()
            print("Last annotation undone")

    elif key == ord('s'):
        save_annotations()

    elif key == 27:
        break
    elif key == ord('d'):
        if selected_box is not None:
            boxes.pop(selected_box)
            selected_box = None
            redraw()

cv2.destroyAllWindows()
