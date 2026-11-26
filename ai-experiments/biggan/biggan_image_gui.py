import torch
from pytorch_pretrained_biggan import BigGAN, truncated_noise_sample
from PIL import Image
import urllib.request
import json
import ssl
import tkinter as tk
from tkinter import ttk
from pathlib import Path

# 1. Bypass SSL verification
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

# 2. Fetch standard ImageNet class labels mapping from Amazon S3 Mirror (fixes 404)
print("Fetching 1,000 ImageNet classes...")
url = "https://s3.amazonaws.com/deep-learning-models/image-models/imagenet_class_index.json"
try:
    response = urllib.request.urlopen(url, context=ctx)
    class_idx = json.loads(response.read())
    
    # Sort keys sequentially (0 to 999)
    sorted_keys = sorted(class_idx.keys(), key=int)
    
    # Clean text to use uniform spaces instead of underscores
    # Note: S3 format is {"0": ["n01440764", "tench"]}, so class_idx[key][1] gives the name
    all_classes = [class_idx[key][1].replace('_', ' ') for key in sorted_keys]
    
    # REVERSE MAPPING: "goldfish" -> 1 (Crucial for PyTorch)
    text_to_index = {name: idx for idx, name in enumerate(all_classes)}
    print("Classes loaded successfully!")
except Exception as e:
    print(f"Error fetching data: {e}")
    all_classes = ["Error loading classes"]
    text_to_index = {}

# 3. Device selection using torch.device
device = torch.device("mps" if torch.backends.mps.is_available() else ("cuda" if torch.cuda.is_available() else "cpu"))

def generate():
    # Grab selections from both dropdowns
    selected_1 = combo1.get()
    selected_2 = combo2.get()
    
    # Validate both selections exist in our index map
    if selected_1 not in text_to_index or selected_2 not in text_to_index:
        print("Please ensure both dropdowns have a valid class selected!")
        return

    idx1 = text_to_index[selected_1]
    idx2 = text_to_index[selected_2]

    print("Loading BigGAN model...")
    model = BigGAN.from_pretrained('biggan-deep-512').to(device)
    model.eval() 

    batch_size = 5
    truncation = 0.2

    # Initialize empty class vector
    class_vector = torch.zeros(batch_size, 1000, device=device)
    
    # SPLIT THE VALUE: 1.0 total divided by 2 choices = 0.5 each
    class_vector[:, idx1] = 0.5
    class_vector[:, idx2] = 0.5

    print(f"Generating {batch_size} hybrid images ({selected_1} + {selected_2}) on {device}...")

    noise_np = truncated_noise_sample(truncation=truncation, batch_size=batch_size)
    noise = torch.tensor(noise_np, dtype=torch.float32, device=device)

    with torch.no_grad():
        outputs = model(noise, class_vector, truncation)
        outputs = torch.clamp((outputs + 1.0) / 2.0, 0.0, 1.0)
        outputs = (outputs * 255).to(torch.uint8).permute(0, 2, 3, 1).cpu().numpy()

    for i in range(batch_size):
        img = Image.fromarray(outputs[i])
        img.save(Path(__file__).resolve().parent / f"output_hybrid_{i}.png")
        
    print("Generation complete! Images saved.")

# Filter function that dynamically checks which combobox triggered it
def filter_options(event):
    widget = event.widget  # Identifies if combo1 or combo2 was typed in
    typed_text = widget.get()
    
    if typed_text == '':
        widget['values'] = all_classes
    else:
        filtered_data = [item for item in all_classes if typed_text.lower() in item.lower()]
        widget['values'] = filtered_data
    
    widget.event_generate('<Down>')

# --- UI Setup ---
root = tk.Tk()
root.title("super advanced ai stable diffusion gpt image")
root.geometry("450x350")

label = tk.Label(root, text="BigGAN Class Blender", font=("Arial", 16, "bold"))
label.pack(pady=15)

# Dropdown 1 Configuration
label_c1 = tk.Label(root, text="Select First Concept:", font=("Arial", 10))
label_c1.pack()
combo1 = ttk.Combobox(root, width=35, font=("Arial", 11))
combo1['values'] = all_classes
combo1.set("goldfish")
combo1.pack(pady=5)
combo1.bind('<KeyRelease>', filter_options)

# Dropdown 2 Configuration
label_c2 = tk.Label(root, text="Select Second Concept (to blend):", font=("Arial", 10))
label_c2.pack(pady=(10, 0))
combo2 = ttk.Combobox(root, width=35, font=("Arial", 11))
combo2['values'] = all_classes
combo2.set("tiger cat")
combo2.pack(pady=5)
combo2.bind('<KeyRelease>', filter_options)

# Action Button
button = tk.Button(root, text="Generate Hybrid!", font=("Arial", 12, "bold"), bg="green", command=generate)
button.pack(pady=25)

root.mainloop()
