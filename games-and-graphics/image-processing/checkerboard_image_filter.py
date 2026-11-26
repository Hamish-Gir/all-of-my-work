from pathlib import Path

from PIL import Image
import math
# Convert to RGB to guarantee 3 channels (r, g, b)
img = Image.open(Path(__file__).resolve().parent / "wall.png").convert("RGB")
pixels = img.load()
width, height = img.size

for x in range(width):
    for y in range(height):
        r, g, b = pixels[x, y]

        if (x + y) % 2 == 0:
            pixels[x, y] = (0,0,0)

        if (x + y) % 2 != 0:
                    pixels[x, y] = (int(r*1.15),int(g*1.15),int(b*1.15))

img.show("output.jpg")