#!/usr/bin/env python3
"""Generate a custom speaker/audio icon for Little Puddle."""

from google import genai
from google.genai import types
from PIL import Image
import io, os

API_KEY = "AIzaSyDW5H9ILwYzDUnoiYSC0C-rd8A_rLmbtU0"
client = genai.Client(api_key=API_KEY)
MODEL = "gemini-2.0-flash-exp-image-generation"

ref_img = Image.open("/opt/little-puddle/assets/logo-c-puddle-face.png")

ICONS = [
    {
        "name": "speaker",
        "desc": (
            "A cute, playful speaker/audio icon in the Little Puddle style. "
            "Soft blue (#6EC5FF) speaker cone shape with gentle sound wave ripples coming out. "
            "The sound waves look like little water ripples. Kawaii style, rounded edges, "
            "clean flat vector look. Small bubble highlights. White background. No text. "
            "Simple icon suitable for use at small sizes (32-48px). "
            "Matches the soft, friendly, water-themed aesthetic of a children's learning app."
        ),
    },
    {
        "name": "speaker-alt",
        "desc": (
            "A cute speaker/listen icon for a children's water-themed learning app. "
            "Design: a soft blue water droplet (#6EC5FF) with a tiny ear or musical notes around it. "
            "The droplet has a friendly kawaii face listening intently. Rounded, bubbly style. "
            "Clean flat vector illustration. White background. No text. "
            "Should work well at small sizes (32-48px) as a tap-to-listen button icon."
        ),
    },
]

def remove_background(img):
    img = img.convert("RGBA")
    pixels = img.load()
    w, h = img.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = pixels[x, y]
            if r > 240 and g > 240 and b > 240:
                pixels[x, y] = (r, g, b, 0)
            elif r < 15 and g < 15 and b < 15:
                pixels[x, y] = (r, g, b, 0)
    return img

os.makedirs("/opt/little-puddle/assets/icons", exist_ok=True)

for item in ICONS:
    print(f"Generating '{item['name']}'...")
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=[
                "Here is the brand character for reference style. Generate an icon: " + item["desc"],
                ref_img,
            ],
            config=types.GenerateContentConfig(
                response_modalities=["IMAGE", "TEXT"],
            ),
        )
        for part in response.candidates[0].content.parts:
            if part.inline_data and part.inline_data.mime_type.startswith("image/"):
                img = Image.open(io.BytesIO(part.inline_data.data))
                img = remove_background(img)
                path = f"/opt/little-puddle/assets/icons/{item['name']}.png"
                img.save(path, "PNG")
                print(f"  Saved: {path} ({img.size[0]}x{img.size[1]})")
                break
        else:
            print(f"  No image returned.")
    except Exception as e:
        print(f"  Error: {e}")

print("\nDone!")
