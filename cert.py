from PIL import Image, ImageDraw, ImageFont
import csv
import os
template = Image.open("certificate_template.png")
font = ImageFont.truetype("Poppins-Bold.ttf", 70) # Adjust Font Size
os.makedirs("certificates", exist_ok=True)
W, H = template.size
with open("names.csv", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    for row in reader:
        name = row[0].strip().title()
        img = template.copy()
        draw = ImageDraw.Draw(img)
        text_bbox = draw.textbbox((0, 0), name, font=font)
        text_width = text_bbox[2] - text_bbox[0]
        text_height = text_bbox[3] - text_bbox[1]
        x = (W - text_width) / 2
        y = 710 # Adjust Y Position
        draw.text((x, y), name, font=font, fill="black")
        img.save(f"certificates/{name}.png")