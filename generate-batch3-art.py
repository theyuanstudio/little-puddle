#!/usr/bin/env python3
"""Generate thumbnails for Batch 3 games."""
from google import genai
from google.genai import types
from PIL import Image
import io, os, time

API_KEY = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)
MODEL = "gemini-2.5-flash-image"
ref_char = Image.open("/opt/little-puddle/assets/logo-c-puddle-face.png")

GAMES = [
    {
        "slug": "color-mix",
        "thumb_scene": (
            "A beautiful WIDE 16:9 widescreen kawaii illustration filling the entire frame. "
            "A cute round blue puddle character (#6EC5FF) with a green leaf on top acts as an artist, "
            "holding a paintbrush. Two large paint blobs (red and yellow) are merging together in the "
            "center, creating a beautiful orange swirl with sparkles at the mixing point. Paint tubes, "
            "a palette, and colorful splatters surround the scene. "
            "Character is centered, about 25% of image height, looking delighted. "
            "Soft pastel pink and warm tones, kawaii illustration style, no text, no borders."
        ),
    },
    {
        "slug": "shape-sort",
        "thumb_scene": (
            "A beautiful WIDE 16:9 widescreen kawaii illustration filling the entire frame. "
            "A cute round blue puddle character (#6EC5FF) with a green leaf on top is surrounded by "
            "large colorful geometric shapes — a red circle, blue square, green triangle, yellow star, "
            "and pink heart — floating in the air around the character. Each shape has a cute face. "
            "A playful toy room setting with soft orange tones. "
            "Character is centered, about 25% of image height, pointing at a shape. "
            "Kawaii illustration style, no text, no borders."
        ),
    },
    {
        "slug": "body-parts",
        "thumb_scene": (
            "A beautiful WIDE 16:9 widescreen kawaii illustration filling the entire frame. "
            "A cute round blue puddle character (#6EC5FF) with a green leaf on top points at "
            "different body part icons floating around: an eye emoji, a hand, an ear, a foot, a nose. "
            "Each body part has a small label bubble. A cheerful green classroom setting. "
            "Character is centered, about 25% of image height, looking curious and pointing. "
            "Kawaii illustration style, soft green tones, no text, no borders."
        ),
    },
]

THUMB_DIR = "/opt/little-puddle/assets/thumbnails"

def generate_image(prompt, ref_image, output_path, target_size):
    print(f"  Generating: {output_path}")
    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=[f"Here is the character reference. {prompt} The image MUST be in 16:9 widescreen landscape format filling the entire canvas.", ref_image],
                config=types.GenerateContentConfig(response_modalities=["IMAGE", "TEXT"]),
            )
            for part in response.candidates[0].content.parts:
                if part.inline_data and part.inline_data.mime_type.startswith("image/"):
                    img = Image.open(io.BytesIO(part.inline_data.data))
                    if img.mode == "RGBA":
                        bg = Image.new("RGB", img.size, (255, 255, 255))
                        bg.paste(img, mask=img.split()[3])
                        img = bg
                    w, h = img.size
                    tr = 16/9; cr = w/h
                    if cr > tr: nw=int(h*tr); l=(w-nw)//2; img=img.crop((l,0,l+nw,h))
                    elif cr < tr: nh=int(w/tr); t=(h-nh)//2; img=img.crop((0,t,w,t+nh))
                    img = img.resize(target_size, Image.LANCZOS)
                    img.save(output_path, "PNG", optimize=True)
                    img.save(output_path.replace(".png",".webp"), "WEBP", quality=85)
                    print(f"  Saved: {output_path}")
                    return True
            return False
        except Exception as e:
            if "429" in str(e): time.sleep(60*(attempt+1))
            else: print(f"  Error: {e}"); return False
    return False

for g in GAMES:
    print(f"\n=== {g['slug']} ===")
    generate_image(g["thumb_scene"], ref_char, f"{THUMB_DIR}/{g['slug']}.png", (960,540))
    time.sleep(15)
print("\nDone!")
