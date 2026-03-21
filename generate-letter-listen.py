#!/usr/bin/env python3
"""Generate Letter Listen thumbnail and background in the same style as other games."""

from google import genai
from google.genai import types
from PIL import Image
import io, os

API_KEY = "AIzaSyDW5H9ILwYzDUnoiYSC0C-rd8A_rLmbtU0"
client = genai.Client(api_key=API_KEY)
MODEL = "gemini-2.5-flash-image"

ref_char = Image.open("/opt/little-puddle/assets/logo-c-puddle-face.png")

THUMB_SCENE = (
    "A beautiful 16:9 landscape illustration of a magical crystal cave with glowing blue crystals. "
    "The main focal point is centered: a small cute round blue puddle character (#6EC5FF) with a green leaf "
    "on top sits in the center of the image, listening happily with eyes closed. "
    "Soft concentric sound waves and musical notes radiate around the character. "
    "Glowing crystals frame the sides symmetrically, calm underground lake reflects the glow. "
    "All important elements are within the center 60% of the image so it crops well to square. "
    "Character is small (about 15% of image height), centered horizontally. "
    "Kawaii illustration style, soft pastel blues and teals, no text."
)

BG_SCENE = (
    "A beautiful 16:9 landscape illustration of a magical crystal cave with glowing blue crystals, "
    "gentle echoes visualized as soft concentric light rings in the air, and a calm underground lake. "
    "Musical notes and sound waves float softly through the cavern. "
    "Soft blue and teal light emanates from the crystals, peaceful and enchanting atmosphere. "
    "Kawaii illustration style, no characters, no text. Clean and magical."
)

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

                # Also save WebP version
                webp_path = output_path.replace(".png", ".webp")
                img.save(webp_path, "WEBP", quality=85)
                print(f"  Saved: {webp_path}")
                return True
        print(f"  No image returned. Text: {response.text[:200] if response.text else 'none'}")
        return False
    except Exception as e:
        print(f"  Error: {e}")
        return False


print("=== Letter Listen ===")
print("\n1. Thumbnail (960x540)")
generate_image(THUMB_SCENE, ref_char, f"{THUMB_DIR}/letter-listen.png", (960, 540))

print("\n2. Background (1280x720)")
generate_image(BG_SCENE, ref_char, f"{BG_DIR}/letter-listen.png", (1280, 720))

print("\nDone!")
