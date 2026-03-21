#!/usr/bin/env python3
"""Regenerate thumbnails and backgrounds for 7 existing games with concept-representative artwork."""

from google import genai
from google.genai import types
from PIL import Image
import io, os

API_KEY = os.environ.get("GEMINI_API_KEY", "AIzaSyDW5H9ILwYzDUnoiYSC0C-rd8A_rLmbtU0")
client = genai.Client(api_key=API_KEY)
MODEL = "gemini-2.5-flash-image"

ref_char = Image.open("/opt/little-puddle/assets/logo-c-puddle-face.png")

GAMES = [
    {
        "slug": "char-trace",
        "name": "Character Tracing",
        "thumb_scene": (
            "A beautiful 16:9 kawaii illustration of a cute round blue puddle character (#6EC5FF) "
            "with a green leaf on top, holding a large calligraphy brush. Giant Chinese characters "
            "一 二 三 float in the air, made of flowing black ink strokes with splashes and swirls. "
            "The scene has rice paper texture in the background, ink stones, and red seal stamps. "
            "The puddle character is centered and about 25% of image height, looking determined and happy. "
            "All important elements within center 60% for square cropping. "
            "Soft warm tones, golden and cream colors, kawaii illustration style, no text labels."
        ),
        "bg_scene": (
            "A beautiful 16:9 kawaii illustration background of a calligraphy studio scene. "
            "Giant Chinese characters 一 二 三 float in the air, made of flowing black ink strokes "
            "with artistic splashes and swirls. Rice paper texture, ink stones, red seal stamps, "
            "and a large calligraphy brush resting on a stand. "
            "Soft warm tones, golden and cream colors, kawaii illustration style, "
            "no characters, no text labels. Clean and artistic."
        ),
    },
    {
        "slug": "number-find",
        "name": "Number Find",
        "thumb_scene": (
            "A beautiful 16:9 kawaii illustration of a cute round blue puddle character (#6EC5FF) "
            "with a green leaf on top, in a magical garden where large colorful numbers (1, 2, 3, 5, 7, 9) "
            "are playfully hidden among oversized flowers, behind bushes, and peeking from behind trees. "
            "The puddle character holds a magnifying glass, looking excited to search. "
            "A seek-and-find scene with numbers integrated naturally into a lush garden. "
            "Character is centered, about 25% of image height. "
            "All important elements within center 60% for square cropping. "
            "Soft pastel purple and lavender tones, kawaii illustration style, no text labels."
        ),
        "bg_scene": (
            "A beautiful 16:9 kawaii illustration of a magical garden where large colorful numbers "
            "(1, 2, 3, 5, 7, 9) are playfully hidden among oversized flowers, behind bushes, "
            "and peeking from behind trees. A seek-and-find garden scene with numbers integrated "
            "naturally into the lush environment. A magnifying glass rests on the ground. "
            "Soft pastel purple and lavender tones, kawaii illustration style, "
            "no characters, no text labels. Clean and playful."
        ),
    },
    {
        "slug": "letter-trace",
        "name": "Letter Tracing",
        "thumb_scene": (
            "A beautiful 16:9 kawaii illustration of a cute round blue puddle character (#6EC5FF) "
            "with a green leaf on top, sitting at a colorful child's desk. Large dotted-outline letters "
            "A, B, C float above the desk, with dashed lines showing tracing paths and sparkle trails "
            "where letters have been traced. Colorful crayons, pencils, and star stickers scattered around. "
            "The puddle character holds a big pencil, looking focused and happy. "
            "Character is centered, about 25% of image height. "
            "All important elements within center 60% for square cropping. "
            "Soft pastel blue and green tones, kawaii illustration style, no text labels."
        ),
        "bg_scene": (
            "A beautiful 16:9 kawaii illustration of a colorful child's desk scene. "
            "Large dotted-outline letters A, B, C float above, with dashed tracing paths "
            "and sparkle trails. Colorful crayons, pencils, star stickers, and rainbow erasers scattered. "
            "A big pencil rests on the desk. Cheerful classroom atmosphere. "
            "Soft pastel blue and green tones, kawaii illustration style, "
            "no characters, no text labels. Clean and inviting."
        ),
    },
    {
        "slug": "radicals",
        "name": "Chinese Radicals",
        "thumb_scene": (
            "A beautiful 16:9 kawaii illustration of a cute round blue puddle character (#6EC5FF) "
            "with a green leaf on top, in a magical workshop. Glowing Chinese radical components "
            "(氵水 木 火 口 人) float like building blocks, some combining mid-air to form complete characters "
            "with sparkle effects at the join points. Wooden shelves with more radical blocks in the background. "
            "The puddle character reaches up to assemble pieces, looking excited. "
            "Character is centered, about 25% of image height. "
            "All important elements within center 60% for square cropping. "
            "Soft warm pink and rose tones, kawaii illustration style, no text labels."
        ),
        "bg_scene": (
            "A beautiful 16:9 kawaii illustration of a magical character-building workshop. "
            "Glowing Chinese radical components float like building blocks, some combining mid-air "
            "to form complete characters with sparkle effects at the join points. "
            "Wooden shelves with organized radical blocks, warm lantern light. "
            "Soft warm pink and rose tones, kawaii illustration style, "
            "no characters, no text labels. Clean and magical."
        ),
    },
    {
        "slug": "word-world",
        "name": "Word World",
        "thumb_scene": (
            "A beautiful 16:9 kawaii illustration of a cute round blue puddle character (#6EC5FF) "
            "with a green leaf on top, surrounded by cute floating objects with bilingual labels: "
            "a red apple with a small tag, a orange cat, a yellow star, a blue fish. "
            "Each object has a tiny speech bubble showing its Chinese character (苹果, 猫, 星, 鱼). "
            "A colorful picture-dictionary world come to life. "
            "Character is centered, about 25% of image height, pointing at objects happily. "
            "All important elements within center 60% for square cropping. "
            "Bright warm orange and yellow tones, kawaii illustration style, no English text."
        ),
        "bg_scene": (
            "A beautiful 16:9 kawaii illustration of a colorful picture-dictionary world. "
            "Cute floating objects: a red apple, an orange cat, a yellow star, a blue fish, "
            "each with tiny bilingual label tags. Objects arranged in a cheerful garden setting "
            "with soft grass and flowers. "
            "Bright warm orange and yellow tones, kawaii illustration style, "
            "no characters, no text labels. Clean and educational."
        ),
    },
    {
        "slug": "memory-match",
        "name": "Memory Match",
        "thumb_scene": (
            "A beautiful 16:9 kawaii illustration of a cute round blue puddle character (#6EC5FF) "
            "with a green leaf on top, surrounded by oversized playing cards arranged in a grid. "
            "Some cards are flipped showing cute emoji (a sun, a heart, a flower), two matching cards "
            "glow with golden sparkles. Other cards are face-down with a cute puddle-drop pattern. "
            "The puddle character peeks between cards, looking thoughtful with one eye squinting. "
            "Character is centered, about 25% of image height. "
            "All important elements within center 60% for square cropping. "
            "Soft green and teal tones, kawaii illustration style, no text labels."
        ),
        "bg_scene": (
            "A beautiful 16:9 kawaii illustration of oversized playing cards arranged in a grid "
            "on a soft green surface. Some cards flipped showing cute emoji (sun, heart, flower), "
            "two matching cards glow with golden sparkles. Other cards face-down with decorative patterns. "
            "Soft green and teal tones, magical card-game atmosphere, "
            "kawaii illustration style, no characters, no text labels. Clean and playful."
        ),
    },
    {
        "slug": "pattern-puzzle",
        "name": "Pattern Puzzle",
        "thumb_scene": (
            "A beautiful 16:9 kawaii illustration of a cute round blue puddle character (#6EC5FF) "
            "with a green leaf on top, looking at a sequence of large colorful geometric shapes "
            "(circle, square, triangle, circle, square, ?) arranged in a row on a magical conveyor belt. "
            "The last position has a glowing golden question mark. Shapes are vibrant primary colors. "
            "The puddle character has a thinking expression, finger on chin. "
            "Character is centered, about 25% of image height. "
            "All important elements within center 60% for square cropping. "
            "Soft blue and purple tones, kawaii illustration style, no text labels."
        ),
        "bg_scene": (
            "A beautiful 16:9 kawaii illustration of a sequence of large colorful geometric shapes "
            "(circle, square, triangle, circle, square, ?) on a magical conveyor belt. "
            "The last position has a glowing golden question mark. Vibrant primary colored shapes. "
            "Soft blue and purple tones with sparkle effects, "
            "kawaii illustration style, no characters, no text labels. Clean and logical."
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
    print(f"\n=== {game['name']} ({slug}) ===")
    print("1. Thumbnail (960x540)")
    generate_image(game["thumb_scene"], ref_char, f"{THUMB_DIR}/{slug}.png", (960, 540))
    print("2. Background (1280x720)")
    generate_image(game["bg_scene"], ref_char, f"{BG_DIR}/{slug}.png", (1280, 720))

print("\nDone! All concept artwork regenerated.")
