from PIL import Image
import numpy as np
from pathlib import Path

def ft_load(path: str) -> list:
    img = np.array(Image.open(path))
    print("The shape of image is: ", img.shape)
    print(img)
    return img
