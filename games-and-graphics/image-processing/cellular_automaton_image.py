import numpy as np
from PIL import Image
from datetime import datetime

width, height = 20000, 10000

now = datetime.now()
print("Started:", now, "wait a second, probably", (width*height)/10000000, "seconds")

grid = np.zeros((height, width), dtype=bool)

# initial_indices = np.random.choice(width, size=100, replace=False) # size is actually count idk what i meant by size
initial_indices = np.random.choice([width//2], size=1)
grid[0, initial_indices] = True

for y in range(1, height):
    prev_row = grid[y - 1]
    left = np.roll(prev_row, 1)
    right = np.roll(prev_row, -1)
    up = prev_row
    # grid[y] = (up ^ right) | (~left & right)
    grid[y] = (left ^ right)
    # grid[y] = left ^ (up | right)

img = Image.fromarray(grid.astype(np.uint8) * 255, mode='L')

print("Saving image...")
img.save("test.png")

then = datetime.now()
print("Ended:", then, "with a runtime of", then-now)
