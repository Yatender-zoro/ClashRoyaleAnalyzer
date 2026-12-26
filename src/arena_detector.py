
import cv2

IMAGE_PATH = "data/frames/frame_0030.jpg"
OUTPUT_PATH = "data/frames/arena_regions.jpg"

image = cv2.imread(IMAGE_PATH)

if image is None:
    raise Exception("Could not load image")

height, width = image.shape[:2]

print(f"Image size: {width}x{height}")

# Approximate regions: (x1, y1, x2, y2)
regions = {
    "Opponent UI": (10, 60, 380, 200),
    "Match Timer": (470, 190, 576, 260),
    "Battlefield": (15, 300, 561, 1145),
    "Player Cards": (5, 1165, 390, 1278),
    "Player Elixir": (10, 1278, 560, 1328)
}

for name, (x1, y1, x2, y2) in regions.items():

    cv2.rectangle(
        image,
        (x1, y1),
        (x2, y2),
        (0, 255, 0),
        2
    )

    cv2.putText(
        image,
        name,
        (x1 + 5, y1 + 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (0, 255, 0),
        1
    )

cv2.imwrite(OUTPUT_PATH, image)

print("Arena regions marked!")
print("Saved to:", OUTPUT_PATH)

cv2.imshow("Arena Region Detection", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
