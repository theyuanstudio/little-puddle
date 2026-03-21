#!/usr/bin/env python3
"""Generate streak milestone character expressions for Little Puddle."""

from google import genai
from google.genai import types
from PIL import Image
import io, os

API_KEY = "AIzaSyDW5H9ILwYzDUnoiYSC0C-rd8A_rLmbtU0"
client = genai.Client(api_key=API_KEY)
MODEL = "gemini-2.0-flash-exp-image-generation"

BASE_STYLE = (
    "A cute round blue puddle character seen from a 3/4 angle, kawaii style. "
    "The character is a soft blue circle (#6EC5FF) with subtle ripple rings, "
    "a small green leaf sprouting from the top, small white bubble highlights, "
    "and a tiny cute face. Flat illustration style, clean vector look, white background. "
    "No text. Consistent character design matching this exact style. "
)

ref_img = Image.open("/opt/little-puddle/assets/logo-c-puddle-face.png")
# Also pass happy expression as reference for style consistency
happy_ref = Image.open("/opt/little-puddle/assets/character/happy.png")

EXPRESSIONS = [
    {
        "name": "streak-warm",
        "desc": "Confident and proud smile, eyes sparkling with determination. A small warm orange flame/glow effect around the character. The puddle looks warm and fired up but still cute. Slight warm orange tint to the highlights. Feeling good!",
    },
    {
        "name": "streak-fire",
        "desc": "Extremely pumped up expression, wide excited eyes with star sparkles, huge grin. Surrounded by stylized cartoon flames (orange and yellow). The puddle character looks like it's ON FIRE (in a cute way). Dynamic pose with motion lines. Epic streak energy!",
    },
    {
        "name": "streak-blazing",
        "desc": "Ultimate power mode! The puddle character has lightning bolt eyes, an epic confident smirk, surrounded by electric sparks and golden lightning bolts. A golden aura/glow around the character. Crown or halo of stars above. Maximum streak legendary status! Still cute but legendary.",
    },
]

os.makedirs("/opt/little-puddle/assets/character", exist_ok=True)

def remove_background(img):
    """Remove white and near-white backgrounds."""
    img = img.convert("RGBA")
    pixels = img.load()
    w, h = img.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = pixels[x, y]
            # Remove white/near-white
            if r > 240 and g > 240 and b > 240:
                pixels[x, y] = (r, g, b, 0)
            # Remove black/near-black
            elif r < 15 and g < 15 and b < 15:
                pixels[x, y] = (r, g, b, 0)
    return img

for item in EXPRESSIONS:
    print(f"Generating '{item['name']}'...")
    prompt = BASE_STYLE + item["desc"]
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=[
                "Here is the base character design and a happy expression for style reference. Generate a new expression of this exact same character: " + prompt,
                ref_img,
                happy_ref,
            ],
            config=types.GenerateContentConfig(
                response_modalities=["IMAGE", "TEXT"],
            ),
        )
        for part in response.candidates[0].content.parts:
            if part.inline_data and part.inline_data.mime_type.startswith("image/"):
                img = Image.open(io.BytesIO(part.inline_data.data))
                img = remove_background(img)
                path = f"/opt/little-puddle/assets/character/{item['name']}.png"
                img.save(path, "PNG")
                print(f"  Saved: {path} ({img.size[0]}x{img.size[1]})")
                break
        else:
            print(f"  No image returned. Text: {response.text[:200] if response.text else 'none'}")
    except Exception as e:
        print(f"  Error: {e}")

print("\nDone! Streak expressions generated.")
