import cv2

IMAGE_PATH = "data/frames/frame_0030.jpg"

image = cv2.imread(IMAGE_PATH)

if image is None:
    raise Exception("Could not load image")

cv2.imshow("Tower Detection", image)
cv2.waitKey(0)
cv2.destroyAllWindows()