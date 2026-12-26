import cv2
import arena_mapper as am

image_path = "data/frames/frame_0030.jpg"

image = cv2.imread(image_path)

if image is None:
    raise Exception("Could not load image")

print("Image dimensions:", image.shape)

cv2.imshow("Clash Royale Frame", image)

cv2.waitKey(0)
cv2.destroyAllWindows()

