#!/usr/bin/env python3
"""Generate thumbnails for Batch 1 games."""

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
        "slug": "sound-safari",
        "thumb_scene": (
            "A beautiful WIDE 16:9 widescreen kawaii illustration filling the entire frame edge to edge. "
            "A cute round blue puddle character (#6EC5FF) with a green leaf on top wears headphones "
            "and is surrounded by friendly animals — a cat, dog, bird, frog, and panda — each with "
            "a speech bubble showing musical notes or sound waves. A lush safari meadow setting with "
            "soft orange and warm tones. The puddle character is centered, about 25% of image height, "
            "cupping one ear and listening. No text, no borders, no black bars. "
            "Kawaii illustration style, soft pastel orange tones."
        ),
    },
    {
        "slug": "rhyme-time",
        "thumb_scene": (
            "A beautiful WIDE 16:9 widescreen kawaii illustration filling the entire frame edge to edge. "
            "A cute round blue puddle character (#6EC5FF) with a green leaf on top sits among pairs of "
            "rhyming objects: a cat wearing a hat, a dog sitting on a log, a star next to a car. "
            "The objects are connected by glowing dotted lines showing they rhyme. A whimsical purple "
            "and lavender storybook setting. The puddle character is centered, about 25% of image height, "
            "looking delighted. No text labels, no borders, no black bars. "
            "Kawaii illustration style, soft pastel purple tones."
        ),
    },
    {
        "slug": "odd-one-out",
        "thumb_scene": (
            "A beautiful WIDE 16:9 widescreen kawaii illustration filling the entire frame edge to edge. "
            "A cute round blue puddle character (#6EC5FF) with a green leaf on top looks thoughtfully "
            "at a row of 4 items: 3 fruits (apple, banana, grape) and 1 dog, with the dog looking "
            "confused and slightly out of place. The puddle character has a magnifying glass and a "
            "detective expression. A warm golden classroom setting. Character is centered, about 25% "
            "of image height. No text, no borders, no black bars. "
            "Kawaii illustration style, soft warm golden tones."
        ),
    },
    {
        "slug": "big-small",
        "thumb_scene": (
            "A beautiful WIDE 16:9 widescreen kawaii illustration filling the entire frame edge to edge. "
            "A cute round blue puddle character (#6EC5FF) with a green leaf on top stands between "
            "a giant friendly elephant and a tiny ant, looking up at one and down at the other with "
            "amazement. Size comparison visual — the elephant takes up much of the left side, the ant "
            "is very small on the right. A cheerful blue sky meadow setting. Character is centered, "
            "about 25% of image height. No text, no borders, no black bars. "
            "Kawaii illustration style, soft pastel blue tones."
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
                contents=[
                    f"Here is the character reference. {prompt} The image MUST be in 16:9 widescreen landscape format filling the entire canvas.",
                    ref_image,
                ],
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
                    webp_path = output_path.replace(".png", ".webp")
                    img.save(webp_path, "WEBP", quality=85)
                    print(f"  Saved: {output_path} ({img.size[0]}x{img.size[1]})")
                    return True
            print(f"  No image returned.")
            return False
        except Exception as e:
            if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
                wait = 60 * (attempt + 1)
                print(f"  Rate limited, waiting {wait}s...")
                time.sleep(wait)
            else:
                print(f"  Error: {e}")
                return False
    return False

for game in GAMES:
    slug = game["slug"]
    print(f"\n=== {slug} ===")
    generate_image(game["thumb_scene"], ref_char, f"{THUMB_DIR}/{slug}.png", (960, 540))
    print("  Waiting 15s...")
    time.sleep(15)

print("\nDone!")
