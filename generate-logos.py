#!/usr/bin/env python3
"""Generate Little Puddle logo options using Gemini image generation."""

from google import genai
from google.genai import types
from PIL import Image
import io, os, sys

API_KEY = "AIzaSyDW5H9ILwYzDUnoiYSC0C-rd8A_rLmbtU0"
client = genai.Client(api_key=API_KEY)
MODEL = "gemini-2.0-flash-exp-image-generation"

PROMPTS = [
    {
        "name": "logo-a-puddle-sprout",
        "prompt": (
            "Design a simple, clean children's app logo for 'Little Puddle'. "
            "A cute small green sprout growing from a round blue puddle of water, with gentle ripples. "
            "Flat illustration style, minimal details, soft rounded shapes. "
            "Colors: puddle blue #6EC5FF, sprout green #4CAF50, white background. "
            "No text. Icon only. Suitable for a favicon and app icon. "
            "Style: modern flat design like Duolingo or Khan Academy Kids."
        ),
    },
    {
        "name": "logo-b-raindrop-leaf",
        "prompt": (
            "Design a simple children's app logo for 'Little Puddle'. "
            "A round blue water droplet with a small green leaf sprouting from the top. "
            "The droplet has a friendly, gentle feel with a subtle shine highlight. "
            "Flat vector illustration, minimal, clean edges, no gradients. "
            "Colors: blue #6EC5FF, green #4CAF50, white background. "
            "No text. Icon only. Modern minimal app icon style."
        ),
    },
    {
        "name": "logo-c-puddle-face",
        "prompt": (
            "Design a cute children's app logo for 'Little Puddle'. "
            "A round blue puddle shape seen from above with ripple rings, and a tiny smiling face in the center. "
            "A small green sprout leaf at the top edge. Kawaii style, very friendly and approachable for toddlers. "
            "Flat illustration, soft colors: blue #6EC5FF, mint #8DE0C1, green accent. White background. "
            "No text. Icon only. Rounded, bubbly shapes."
        ),
    },
]

os.makedirs("/opt/little-puddle/assets", exist_ok=True)

for i, item in enumerate(PROMPTS):
    print(f"\nGenerating {item['name']}...")
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=item["prompt"],
            config=types.GenerateContentConfig(
                response_modalities=["IMAGE", "TEXT"],
            ),
        )
        # Find image part in response
        for part in response.candidates[0].content.parts:
            if part.inline_data and part.inline_data.mime_type.startswith("image/"):
                img = Image.open(io.BytesIO(part.inline_data.data))
                if img.mode == "RGBA":
                    bg = Image.new("RGB", img.size, (255, 255, 255))
                    bg.paste(img, mask=img.split()[3])
                    img = bg
                path = f"/opt/little-puddle/assets/{item['name']}.png"
                img.save(path, "PNG")
                print(f"  Saved: {path} ({img.size[0]}x{img.size[1]})")
                break
        else:
            print(f"  No image in response. Text: {response.text[:200] if response.text else 'none'}")
    except Exception as e:
        print(f"  Error: {e}")

print("\nDone!")
