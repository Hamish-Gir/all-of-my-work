import io
import random
import requests
from PIL import Image

response = requests.get("https://http.cat/404.jpg")

img = Image.open(io.BytesIO(response.content)).convert("RGB")

response = requests.get("https://http.cat/100.jpg")



length = 1920 * 1080

# Generate 24-bit values (RGB packed into a single 24-bit integer: 0 to 16,777,215)
nums = [random.randint(0, 0xFFFFFF) for _ in range(length)]

model = {}
for i in range(len(nums) - 1):
    current = nums[i]
    next_num = nums[i + 1]

    if current not in model:
        model[current] = []
    model[current].append(next_num)

valid_starts = list(model.keys())
current_num = random.choice(valid_starts) if valid_starts else random.choice(nums)
output = [current_num]

for _ in range(length - 1):
    if current_num in model:
        chosen_num = random.choice(model[current_num])
    else:
        chosen_num = random.choice(nums)

    output.append(chosen_num)
    current_num = chosen_num

print(output)

# YAYAYYAYA image :)
# Unpack each 24-bit integer back into standard 8-bit R, G, B components (0-255)
pixels = [
    ((n >> 16) & 0xFF, (n >> 8) & 0xFF, n & 0xFF)
    for n in output
]

img = Image.new("RGB", (1920, 1080))
img.putdata(pixels)
img.save("24bit_markov_noise.png")