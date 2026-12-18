from load_image import ft_load

from PIL import Image
import numpy as np

def ft_invert(path:str) -> str:
    image = np.array(Image.open(path))
    h, w = image.shape[:2]
    res = np.empty((w, h) + image.shape[2:], dtype=image.dtype)

    res = [[[255 - i for i in image[y, x]] for x in range(w)]for y in range(h)]

    return  Image.fromarray(np.array(res))

def colorize(array, i):
    if i == 3:
        tmp = 0.299 * array[0] + 0.587 * array[1] + 0.114 * array[2]
        array[0] = tmp
        array[1] = tmp
        array[2] = tmp
    else:
        tmp = array[i]
        array[0] = 0
        array[1] = 0
        array[2] = 0
        array[i] = tmp
    return array

def ft_red(path:str) -> str:
    image = np.array(Image.open(path))
    h, w = image.shape[:2]
    res = np.empty((w, h) + image.shape[2:], dtype=image.dtype)

    res = [[colorize(image[y, x], 0) for x in range(w)]for y in range(h)]

    return  Image.fromarray(np.array(res))

def ft_green(path:str) -> str:
    image = np.array(Image.open(path))
    h, w = image.shape[:2]
    res = np.empty((w, h) + image.shape[2:], dtype=image.dtype)

    res = [[colorize(image[y, x], 1) for x in range(w)]for y in range(h)]

    return  Image.fromarray(np.array(res))

def ft_blue(path:str) -> str:
    image = np.array(Image.open(path))
    h, w = image.shape[:2]
    res = np.empty((w, h) + image.shape[2:], dtype=image.dtype)

    res = [[colorize(image[y, x], 2) for x in range(w)]for y in range(h)]

    return  Image.fromarray(np.array(res))

def ft_grey(path:str) -> str:
    image = np.array(Image.open(path))
    h, w = image.shape[:2]
    res = np.empty((w, h) + image.shape[2:], dtype=image.dtype)

    res = [[colorize(image[y, x], 3) for x in range(w)]for y in range(h)]

    return  Image.fromarray(np.array(res))

if __name__ == "__main__":
    image = Image.open("landscape.jpg")
    image.show()
    image = ft_invert("landscape.jpg")
    image.show()
    image = ft_red("landscape.jpg")
    image.show()
    image = ft_green("landscape.jpg")
    image.show()
    image = ft_blue("landscape.jpg")
    image.show()
    image = ft_grey("landscape.jpg")
    image.show()
    image.save("landscape_rotate.jpg")
    print ("After Transpose, ")
    ft_load("landscape_rotate.jpg")
