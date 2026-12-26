def pixel_to_normalized(x, y, width, height):
    return x/width,y/height

def normalized_to_pixel(x, y, width, height):
    return round(x*width),round(y*height)

def get_region_coordinates(image, region):
    x1, y1, x2, y2 = region
    return image[y1:y2,x1:x2]