#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import os

# Create directory if it doesn't exist
os.makedirs('/home/engine/project/DirectorioTuxpan/assets', exist_ok=True)

# Create a new image with green background (matches the theme)
width, height = 1242, 2436  # Typical splash screen dimensions for iPhone
image = Image.new('RGBA', (width, height), (46, 125, 50, 255))  # #2E7D32
draw = ImageDraw.Draw(image)

# Calculate center position
center_x = width // 2
center_y = height // 2

# Draw main logo circle
logo_size = 200
logo_left = center_x - logo_size // 2
logo_top = center_y - logo_size // 2
logo_right = logo_left + logo_size
logo_bottom = logo_top + logo_size

# Draw inner circle (lighter green)
draw.ellipse([logo_left, logo_top, logo_right, logo_bottom], fill=(76, 175, 80, 255))

# Draw location pin circle
pin_size = 40
pin_left = center_x - pin_size // 2
pin_top = center_y - logo_size // 3 - pin_size // 2
pin_right = pin_left + pin_size
pin_bottom = pin_top + pin_size
draw.ellipse([pin_left, pin_top, pin_right, pin_bottom], fill=(255, 255, 255, 255))

# Draw location pin bottom
pin_bottom_width = 30
pin_bottom_height = 40
pin_bottom_left = center_x - pin_bottom_width // 2
pin_bottom_top = center_y + logo_size // 6
pin_bottom_right = pin_bottom_left + pin_bottom_width
pin_bottom_bottom = pin_bottom_top + pin_bottom_height
draw.ellipse([pin_bottom_left, pin_bottom_top, pin_bottom_right, pin_bottom_bottom], fill=(255, 255, 255, 255))

# Draw center dot
dot_size = 12
dot_left = center_x - dot_size // 2
dot_top = center_y - logo_size // 3 - dot_size // 2
draw.ellipse([dot_left, dot_top, dot_left + dot_size, dot_top + dot_size], fill=(46, 125, 50, 255))

# Add title text
try:
    # Try to use a nice font
    title_font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 80)
    subtitle_font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 60)
except:
    # Fallback to default font
    title_font = ImageFont.load_default()
    subtitle_font = ImageFont.load_default()

# Draw "Directorio" text
title_text = "Directorio"
title_bbox = draw.textbbox((0, 0), title_text, font=title_font)
title_width = title_bbox[2] - title_bbox[0]
title_x = center_x - title_width // 2
title_y = logo_bottom + 100
draw.text((title_x, title_y), title_text, fill=(255, 255, 255, 255), font=title_font)

# Draw "Tuxpan" text
tuxpan_text = "Tuxpan"
tuxpan_bbox = draw.textbbox((0, 0), tuxpan_text, font=subtitle_font)
tuxpan_width = tuxpan_bbox[2] - tuxpan_bbox[0]
tuxpan_x = center_x - tuxpan_width // 2
tuxpan_y = title_y + 100
draw.text((tuxpan_x, tuxpan_y), tuxpan_text, fill=(255, 255, 255, 255), font=subtitle_font)

# Draw decorative line
line_width = 200
line_height = 8
line_x = center_x - line_width // 2
line_y = tuxpan_y + 80
draw.rounded_rectangle([line_x, line_y, line_x + line_width, line_y + line_height], 
                      radius=4, fill=(255, 255, 255, 255))

# Save the image
image.save('/home/engine/project/DirectorioTuxpan/assets/splash-icon.png')
print("Splash screen created successfully!")

# Also create a smaller icon version
icon_size = 512
icon_image = image.resize((icon_size, icon_size), Image.Resampling.LANCZOS)
icon_image.save('/home/engine/project/DirectorioTuxpan/assets/icon.png')
print("Icon created successfully!")