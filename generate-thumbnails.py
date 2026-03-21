#!/usr/bin/env python3
"""Generate Little Puddle 16:9 thumbnails for index cards and start screen backgrounds.

Creates two versions per game:
  1. thumbnails/<game>.png   — 16:9 (960×540), environment + character in smaller size
  2. backgrounds/<game>.png  — 16:9 (1280×720), environment only (no blur, used as start screen bg)
"""

from google import genai
from google.genai import types
from PIL import Image
import io, os

API_KEY = "AIzaSyDW5H9ILwYzDUnoiYSC0C-rd8A_rLmbtU0"
client = genai.Client(api_key=API_KEY)
MODEL = "gemini-2.0-flash-exp-image-generation"

# Reference images
ref_char = Image.open("/opt/little-puddle/assets/logo-c-puddle-face.png")

GAMES = [
    {
        "slug": "char-trace",
        "name": "Character Tracing",
        "thumb_scene": (
            "A beautiful 16:9 landscape illustration of a misty bamboo grove with a koi pond, "
            "lotus flowers, and soft morning light. In the bottom-right corner, a small cute "
            "round blue puddle character (#6EC5FF) with a green leaf on top sits happily by the pond. "
            "The character is small relative to the scene (about 15% of the image height). "
            "Kawaii illustration style, soft pastel colors, no text."
        ),
        "bg_scene": (
            "A beautiful 16:9 landscape illustration of a misty bamboo grove with a koi pond, "
            "lotus flowers, and soft morning light filtering through bamboo stalks. "
            "Gentle watercolor feel, soft pastel greens and blues, warm and peaceful atmosphere. "
            "Kawaii illustration style, no characters, no text. Clean and serene."
        ),
    },
    {
        "slug": "number-find",
        "name": "Number Find",
        "thumb_scene": (
            "A beautiful 16:9 landscape illustration of a magical ocean tide pool at a lavender shore. "
            "Starfish, colorful sea glass, smooth pebbles, and gentle waves. "
            "In the bottom-right corner, a small cute round blue puddle character (#6EC5FF) with a green leaf "
            "on top sits in a shallow pool. Character is small (about 15% of image height). "
            "Kawaii illustration style, soft pastel purple and blue tones, no text."
        ),
        "bg_scene": (
            "A beautiful 16:9 landscape illustration of a magical ocean tide pool at a lavender shore. "
            "Starfish, colorful sea glass, smooth pebbles, gentle waves lapping the shore. "
            "Soft pastel purple and blue tones, dreamy coastal atmosphere. "
            "Kawaii illustration style, no characters, no text. Clean and peaceful."
        ),
    },
    {
        "slug": "letter-trace",
        "name": "Letter Tracing",
        "thumb_scene": (
            "A beautiful 16:9 landscape illustration of an enchanted forest stream with stepping stones, "
            "wildflowers, and soft sunlight through trees. Fireflies glow gently. "
            "In the bottom-right corner, a small cute round blue puddle character (#6EC5FF) with a green leaf "
            "on top sits on a mossy stone by the stream. Character is small (about 15% of image height). "
            "Kawaii illustration style, soft pastel greens and golds, no text."
        ),
        "bg_scene": (
            "A beautiful 16:9 landscape illustration of an enchanted forest stream with stepping stones, "
            "wildflowers, and soft golden sunlight filtering through trees. Fireflies glow gently. "
            "Lush moss, gentle brook, peaceful meadow. "
            "Kawaii illustration style, no characters, no text. Clean and inviting."
        ),
    },
    {
        "slug": "radicals",
        "name": "Chinese Radicals",
        "thumb_scene": (
            "A beautiful 16:9 landscape illustration of a Chinese garden with a red arched bridge over a pond, "
            "cherry blossom petals falling, and warm lantern glow at golden hour. "
            "In the bottom-right corner, a small cute round blue puddle character (#6EC5FF) with a green leaf "
            "on top sits by the bridge. Character is small (about 15% of image height). "
            "Kawaii illustration style, soft warm pink and red tones, no text."
        ),
        "bg_scene": (
            "A beautiful 16:9 landscape illustration of a Chinese garden with a red arched bridge over a pond, "
            "cherry blossom petals gently falling, warm lantern glow at golden hour. "
            "Traditional architecture elements, peaceful water reflections. "
            "Kawaii illustration style, no characters, no text. Clean and atmospheric."
        ),
    },
    {
        "slug": "word-world",
        "name": "Word World",
        "thumb_scene": (
            "A beautiful 16:9 landscape illustration of a tropical rain garden with a gentle rain shower, "
            "a rainbow arching across the sky, lush green leaves, and splashing puddles. "
            "In the bottom-right corner, a small cute round blue puddle character (#6EC5FF) with a green leaf "
            "on top sits happily in a puddle. Character is small (about 15% of image height). "
            "Kawaii illustration style, bright greens and warm yellows, no text."
        ),
        "bg_scene": (
            "A beautiful 16:9 landscape illustration of a tropical rain garden with a gentle rain shower, "
            "a rainbow arching across the sky, lush green palm leaves, lily pads on puddles. "
            "Warm golden sunlight through rain, vibrant and joyful atmosphere. "
            "Kawaii illustration style, no characters, no text. Clean and lush."
        ),
    },
    {
        "slug": "memory-match",
        "name": "Memory Match",
        "thumb_scene": (
            "A beautiful 16:9 landscape illustration of a mirror pond at dusk in a magical forest. "
            "Still water with perfect reflections, glowing mushrooms, fireflies, and soft purple twilight. "
            "In the bottom-right corner, a small cute round blue puddle character (#6EC5FF) with a green leaf "
            "on top sits by the glowing pond. Character is small (about 15% of image height). "
            "Kawaii illustration style, soft purples and teals, no text."
        ),
        "bg_scene": (
            "A beautiful 16:9 landscape illustration of a mirror pond at dusk in a magical forest. "
            "Still water with perfect reflections, glowing mushrooms, fireflies, soft purple twilight sky. "
            "Enchanted and peaceful atmosphere. "
            "Kawaii illustration style, no characters, no text. Clean and magical."
        ),
    },
    {
        "slug": "pattern-puzzle",
        "name": "Pattern Puzzle",
        "thumb_scene": (
            "A beautiful 16:9 landscape illustration of a cascading waterfall over colorful striped rocks. "
            "Mist, ferns, tiny rainbows in the spray, and layered purple and pink rock formations. "
            "In the bottom-right corner, a small cute round blue puddle character (#6EC5FF) with a green leaf "
            "on top sits at the base of the waterfall. Character is small (about 15% of image height). "
            "Kawaii illustration style, soft purples and pinks, no text."
        ),
        "bg_scene": (
            "A beautiful 16:9 landscape illustration of a cascading waterfall over colorful layered rocks. "
            "Mist, ferns, tiny rainbows in the spray, purple and pink striped rock formations. "
            "Serene and mesmerizing, rhythmic natural patterns. "
            "Kawaii illustration style, no characters, no text. Clean and beautiful."
        ),
    },
]

THUMB_DIR = "/opt/little-puddle/assets/thumbnails"
BG_DIR = "/opt/little-puddle/assets/backgrounds"
os.makedirs(THUMB_DIR, exist_ok=True)
os.makedirs(BG_DIR, exist_ok=True)


def generate_image(prompt, ref_image, output_path, target_size):
    """Generate an image with Gemini and resize to target 16:9 dimensions."""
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
                # Convert RGBA to RGB
                if img.mode == "RGBA":
                    bg = Image.new("RGB", img.size, (255, 255, 255))
                    bg.paste(img, mask=img.split()[3])
                    img = bg
                # Crop to 16:9 if needed, then resize
                w, h = img.size
                target_ratio = 16 / 9
                current_ratio = w / h
                if current_ratio > target_ratio:
                    # Too wide, crop sides
                    new_w = int(h * target_ratio)
                    left = (w - new_w) // 2
                    img = img.crop((left, 0, left + new_w, h))
                elif current_ratio < target_ratio:
                    # Too tall, crop top/bottom
                    new_h = int(w / target_ratio)
                    top = (h - new_h) // 2
                    img = img.crop((0, top, w, top + new_h))
                img = img.resize(target_size, Image.LANCZOS)
                img.save(output_path, "PNG", optimize=True)
                print(f"  Saved: {output_path} ({img.size[0]}x{img.size[1]})")
                return True
        print(f"  No image returned. Text: {response.text[:200] if response.text else 'none'}")
        return False
    except Exception as e:
        print(f"  Error: {e}")
        return False


for game in GAMES:
    slug = game["slug"]
    print(f"\n=== {game['name']} ({slug}) ===")

    # 1. Thumbnail (960x540) — environment + small character
    thumb_path = f"{THUMB_DIR}/{slug}.png"
    generate_image(game["thumb_scene"], ref_char, thumb_path, (960, 540))

    # 2. Background (1280x720) — environment only, no blur
    bg_path = f"{BG_DIR}/{slug}.png"
    generate_image(game["bg_scene"], ref_char, bg_path, (1280, 720))

print("\nDone! All thumbnails and backgrounds generated.")
print(f"Thumbnails: {THUMB_DIR}/")
print(f"Backgrounds: {BG_DIR}/")
