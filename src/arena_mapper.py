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

def pixel_to_arena(x, y):
    if(x<ARENA["x1"] or x>=ARENA["x2"] or y<ARENA["y1"] or y>=ARENA["y2"]):
        return None
    col = int((x - ARENA["x1"]) / tile_width)
    row = int((y - ARENA["y1"]) / tile_height)
    return row, col
    
def arena_to_pixel(row, col):
    if row < 0 or row >= ROWS or col < 0 or col >= COLS:
        return None
    x = ARENA["x1"] + (col + 0.5) * tile_width
    y = ARENA["y1"] + (row + 0.5) * tile_height
    return round(x), round(y)

print(pixel_to_arena(15, 300))
print(pixel_to_arena(561, 500))
print(pixel_to_arena(100, 400))



# 1 row => 25.47
# 1 col = 31.56


# x,y at which col,row => x/31.56 , y/25.47