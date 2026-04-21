import pandas as pd
from PIL import Image, ImageDraw, ImageFont
import os

# Create output folder
os.makedirs("JAM certificates", exist_ok=True)

# Load Excel
df = pd.read_excel("student.xlsx")

# Load your template
template = Image.open("template.png").convert("RGB")


# Fonts (you can change later)
font_name = ImageFont.truetype(r"C:\Jam certificate\Playfair_Display\static\PlayfairDisplay-Regular.ttf", 20)
font_text = ImageFont.truetype(r"C:\Jam certificate\Playfair_Display\static\PlayfairDisplay-Regular.ttf", 20)

for i, row in df.iterrows():
   
    first_name = str(row['Name'])
    surname = str(row['Surname'])

    name = f"{first_name} {surname}"

    full_name = f" {name}"

    # Copy template
    img = template.copy()
    draw = ImageDraw.Draw(img)

    # -------------------------
    # 🎯 EXACT TEXT PLACEMENT
    # -------------------------

    # 1. Name (first blank line)
    w = draw.textbbox((0, 0), full_name, font=font_name)[2]
    draw.text(((img.width - w) / 2, 365), full_name, fill="black", font=font_name)

    # 2. From (second line)
    from_text = "Sinhgad College of Engineering,Pune"
    w = draw.textbbox((0, 0), from_text, font=font_text)[2]
    draw.text(((img.width - w) / 2-15, 396), from_text, fill="black", font=font_text)

    # 3. Event (third line)
    event_text = "Jam Techtonic Event - 2026"
    w = draw.textbbox((0, 0), event_text, font=font_text)[2]
    draw.text(((img.width -w) / 2 +50, 430), event_text, fill="black", font=font_text)

    # Save certificate
    img.save(f"JAM certificates/{name}_certificate.png")

print("✅ Done! All certificates generated.")