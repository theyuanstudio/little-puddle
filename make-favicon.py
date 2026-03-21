#!/usr/bin/env python3
"""Create favicon and smaller logo sizes from logo-c."""
from PIL import Image
import os

src = Image.open("/opt/little-puddle/assets/logo-c-puddle-face.png")

# Favicon 32x32
ico = src.resize((32, 32), Image.LANCZOS)
ico.save("/opt/little-puddle/favicon.ico", "ICO")

# Apple touch icon 180x180
apple = src.resize((180, 180), Image.LANCZOS)
apple.save("/opt/little-puddle/apple-touch-icon.png", "PNG")

# Header logo 96px for the homepage
header = src.resize((96, 96), Image.LANCZOS)
header.save("/opt/little-puddle/assets/logo-96.png", "PNG")

# Copy the full logo as logo.png
src.save("/opt/little-puddle/assets/logo.png", "PNG")

print("Created: favicon.ico, apple-touch-icon.png, assets/logo-96.png, assets/logo.png")
