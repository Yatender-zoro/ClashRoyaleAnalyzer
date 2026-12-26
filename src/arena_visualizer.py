import cv2

IMAGE_PATH = "data/frames/frame_0030.jpg"
OUTPUT_PATH = "data/frames/arena_grid.jpg"
ARENA = {
    "x1": 4,
    "y1": 320,
    "x2": 572,
    "y2": 1135
}

ROWS = 32
COLS = 18
tile_width = (ARENA["x2"] - ARENA["x1"]) / COLS
tile_height = (ARENA["y2"] - ARENA["y1"]) / ROWS
image = cv2.imread(IMAGE_PATH)

if image is None:
    raise Exception("Could not load image")

for i in range(COLS+1):
    x = round(ARENA["x1"] + i * tile_width)
    
    cv2.line(image,(x,ARENA["y1"]),(x,ARENA["y2"]),(0,236,192),3)
    

for i in range(ROWS+1):
    y = round(ARENA["y1"] + i * tile_height)
    cv2.line(image,(ARENA["x1"],y),(ARENA["x2"],y),(0,0,192),3)

cv2.imwrite(OUTPUT_PATH, image)
cv2.imshow("Arena Grid", image)

cv2.waitKey(0)

cv2.destroyAllWindows()