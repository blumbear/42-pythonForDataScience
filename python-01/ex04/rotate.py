from load_image import ft_load

from PIL import Image
import numpy as np

def rotate_image(path: str, rotate: int=2):
    rotate = rotate % 4
    image = np.array(Image.open(path))
    h, w = image.shape[:2]
    res = np.empty((w, h) + image.shape[2:], dtype=image.dtype)


    if rotate == 1:
        res = [[image[x, w - 1 - y] for x in range(h)]for y in range(w)]
    if rotate == 2:
        res = [[image[w - y - 1, h - x - 1] for x in range(h)]for y in range(w)]
    if rotate == 3:
        res = [[image[h - x - 1, y - 1] for x in range(h)]for y in range(w)]
    if rotate == 4:
        res = [i for i in image]
    return Image.fromarray(np.array(res))

if __name__ == "__main__":
    image = Image.open("animal.jpeg")
    image.show()
    image = rotate_image("animal.jpeg", rotate=1)
    image.show()
    image = rotate_image("animal.jpeg", rotate=2)
    image.show()
    image = rotate_image("animal.jpeg", rotate=3)
    image.show()
    image = rotate_image("animal.jpeg", rotate=8)
    image.show()
    image.save("animal_rotate.jpeg")
    print ("After Transpose, ")
    ft_load("animal_rotate.jpeg")



# 0,0 -> max, 0
# max, 0 -> max, max
# max, max -> 0, max
# 0, max -> 0, 0