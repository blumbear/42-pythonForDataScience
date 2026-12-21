from load_image import ft_load

import numpy as np
from PIL import Image

def zoom_image(path: str, zoom: float = 2):
    img = Image.open(path).convert("L")
    arr = np.array(img)

    h, w = arr.shape

    # Zoom centré
    new_h = int(h / zoom)
    new_w = int(w / zoom)

    y = (h - new_h) // 2
    x = (w - new_w) // 2

    cropped = arr[y:y + new_h, x:x + new_w]

    # Redimensionnement en 400x400
    result = Image.fromarray(cropped).resize(
        (400, 400),
        Image.Resampling.LANCZOS
    )

    # Ajout de la dimension du canal
    return result

if __name__ == "__main__":
    ft_load("animal.jpeg")
    image = zoom_image("animal.jpeg", zoom=2)
    image.show()
    image.save("animal_zoom.jpeg")
    print ("After slicing, ")
    ft_load("animal_zoom.jpeg")
