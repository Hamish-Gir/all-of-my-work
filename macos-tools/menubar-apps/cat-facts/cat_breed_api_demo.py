import requests
import random
url = "https://catfact.ninja/breeds?limit=99"
response = requests.get(url, timeout=3).json
data = response()
random = random.randint(0,97)
cat = data["data"][random]
print(cat["breed"], cat["country"], cat["origin"], cat["coat"], cat["pattern"])