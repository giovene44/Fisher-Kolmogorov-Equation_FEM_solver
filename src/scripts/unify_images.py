from PIL import Image
import os
import math

images_folder = os.path.join("..", "..","EspositoGrassiVenezia" ,"text", "report", f"img/")

# Lista dei file PNG da unire
images = [os.path.join(images_folder, f"1D_t={i}.png") for i in range(0, 801, 100)]

# Apri le immagini
imgs = [Image.open(i) for i in images]

# Determina la larghezza e altezza totali
widths, heights = zip(*(i.size for i in imgs))

# Per unire verticalmente
total_width = max(widths)
total_height = sum(heights)
n_images=len(imgs)
# Calculate rows and columns for most square arrangement
n_cols = math.ceil(math.sqrt(n_images))
n_rows = math.ceil(n_images / n_cols)

# For grid arrangement
total_width = n_cols * max(widths)
total_height = n_rows * max(heights)
# Crea nuova immagine vuota
new_img = Image.new('RGBA', (total_width, total_height))

# Incolla le immagini nella griglia
for index, img in enumerate(imgs):
    row = index // n_cols
    col = index % n_cols
    new_img.paste(img, (col * max(widths), row * max(heights)))

# Salva il risultato
new_img.save(os.path.join("..", "..","EspositoGrassiVenezia" ,"text", "report", f"img/combined_1D.png"))
