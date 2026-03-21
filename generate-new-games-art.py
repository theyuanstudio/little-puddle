#!/usr/bin/env python3
"""Generate thumbnails and backgrounds for First Letter and Count & Tap games."""

from google import genai
from google.genai import types
from PIL import Image
import io, os

API_KEY = "AIzaSyDW5H9ILwYzDUnoiYSC0C-rd8A_rLmbtU0"
client = genai.Client(api_key=API_KEY)
MODEL = "gemini-2.5-flash-image"

ref_char = Image.open("/opt/little-puddle/assets/logo-c-puddle-face.png")

GAMES = [
    {
        "slug": "first-letter",
        "thumb_scene": (
            "A beautiful 16:9 landscape illustration of a sunny meadow with a giant open storybook "
            "lying in the grass, surrounded by friendly woodland animals and scattered alphabet blocks. "
            "Butterflies and dandelion seeds float in warm golden light. "
            "In the center, a small cute round blue puddle character (#6EC5FF) with a green leaf "
            "on top sits on the open book, looking curious. Character is small (about 15% of image height), centered. "
            "All important elements within center 60% for square cropping. "
            "Kawaii illustration style, soft pastel greens and golds, no text."
        ),
        "bg_scene": (
            "A beautiful 16:9 landscape illustration of a sunny meadow with a giant open storybook "
            "lying in the grass, surrounded by friendly woodland animals and scattered alphabet blocks. "
            "Butterflies and dandelion seeds float in warm golden light. "
            "Lush green grass, wildflowers, gentle rolling hills in the background. "
            "Kawaii illustration style, no characters, no text. Clean, warm, and inviting."
        ),
    },
    {
        "slug": "count-tap",
        "thumb_scene": (
            "A beautiful 16:9 landscape illustration of a magical night sky garden with glowing "
            "fireflies arranged in small countable groups. Soft purple and lavender flowers, "
            "a crescent moon, and twinkling stars above. "
            "In the center, a small cute round blue puddle character (#6EC5FF) with a green leaf "
            "on top sits on a mushroom, looking up at the fireflies with wonder. "
            "Character is small (about 15% of image height), centered. "
            "All important elements within center 60% for square cropping. "
            "Kawaii illustration style, soft pastel purples and blues, no text."
        ),
        "bg_scene": (
            "A beautiful 16:9 landscape illustration of a magical night sky garden with glowing "
            "fireflies, soft purple and lavender flowers, a crescent moon, and twinkling stars. "
            "Gentle purple twilight, enchanted mushrooms, dewdrops on leaves. "
            "Kawaii illustration style, no characters, no text. Clean, magical, and dreamy."
        ),
    },
]

THUMB_DIR = "/opt/little-puddle/assets/thumbnails"
BG_DIR = "/opt/little-puddle/assets/backgrounds"


def generate_image(prompt, ref_image, output_path, target_size):
    print(f"  Generating: {output_path}")
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=[
                f"Here is the character reference. {prompt} The image MUST be in 16:9 widescreen landscape format.",
                ref_image,
            ],
            config=types.GenerateContentConfig(
                response_modalities=["IMAGE", "TEXT"],
            ),
        )
        for part in response.candidates[0].content.parts:
            if part.inline_data and part.inline_data.mime_type.startswith("image/"):
                img = Image.open(io.BytesIO(part.inline_data.data))
                if img.mode == "RGBA":
                    bg = Image.new("RGB", img.size, (255, 255, 255))
                    bg.paste(img, mask=img.split()[3])
                    img = bg
                w, h = img.size
                target_ratio = 16 / 9
                current_ratio = w / h
                if current_ratio > target_ratio:
                    new_w = int(h * target_ratio)
                    left = (w - new_w) // 2
                    img = img.crop((left, 0, left + new_w, h))
                elif current_ratio < target_ratio:
                    new_h = int(w / target_ratio)
                    top = (h - new_h) // 2
                    img = img.crop((0, top, w, top + new_h))
                img = img.resize(target_size, Image.LANCZOS)
                img.save(output_path, "PNG", optimize=True)
                print(f"  Saved: {output_path} ({img.size[0]}x{img.size[1]})")
                webp_path = output_path.replace(".png", ".webp")
                img.save(webp_path, "WEBP", quality=85)
                print(f"  Saved: {webp_path}")
                return True
        print(f"  No image returned. Text: {response.text[:200] if response.text else 'none'}")
        return False
    except Exception as e:
        print(f"  Error: {e}")
        return False


for game in GAMES:
    slug = game["slug"]
    print(f"\n=== {slug} ===")
    print("1. Thumbnail (960x540)")
    generate_image(game["thumb_scene"], ref_char, f"{THUMB_DIR}/{slug}.png", (960, 540))
    print("2. Background (1280x720)")
    generate_image(game["bg_scene"], ref_char, f"{BG_DIR}/{slug}.png", (1280, 720))

print("\nDone!")
