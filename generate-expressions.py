#!/usr/bin/env python3
"""Generate Little Puddle character expressions for use across the learning experience."""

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

# Also pass the original image as reference
ref_img = Image.open("/opt/little-puddle/assets/logo-c-puddle-face.png")

EXPRESSIONS = [
    {
        "name": "happy",
        "desc": "Big cheerful smile, eyes are happy crescents (^_^), slight bounce pose. Celebrating! Small sparkles around.",
        "use": "Correct answer, celebration"
    },
    {
        "name": "thinking",
        "desc": "One eyebrow raised, small 'o' mouth, looking upward to the right. A tiny question mark floating nearby. Curious and pondering.",
        "use": "Presenting a question, waiting for answer"
    },
    {
        "name": "surprised",
        "desc": "Wide round eyes, small open mouth saying 'wow!', slight jump effect. Small stars around. Amazed and excited.",
        "use": "Achievement, streak, new record"
    },
    {
        "name": "encouraging",
        "desc": "Warm gentle smile, eyes soft and kind, slight head tilt. A small heart floating nearby. Supportive and reassuring.",
        "use": "After wrong answer, try again"
    },
    {
        "name": "waving",
        "desc": "Happy smile, one small arm/ripple waving hello. Friendly and welcoming. Eyes are bright and open.",
        "use": "Welcome screen, greeting"
    },
    {
        "name": "sleeping",
        "desc": "Eyes closed peacefully, small 'zzz' floating above. Calm and restful. The leaf droops slightly. Peaceful.",
        "use": "Idle state, goodbye screen"
    },
    {
        "name": "excited",
        "desc": "Huge grin, sparkly star eyes, bouncing up with small motion lines below. Extremely enthusiastic and pumped up.",
        "use": "Level up, big achievement"
    },
    {
        "name": "giggling",
        "desc": "Eyes squeezed shut laughing, rosy cheeks, mouth open in a giggle. Small 'hehe' energy. Playful and silly.",
        "use": "Funny wrong answer sounds, playful moments"
    },
]

os.makedirs("/opt/little-puddle/assets/character", exist_ok=True)

for item in EXPRESSIONS:
    print(f"Generating '{item['name']}'... ({item['use']})")
    prompt = BASE_STYLE + item["desc"]
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=[
                "Here is the base character design. Generate a new expression of this exact same character: " + prompt,
                ref_img,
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
                path = f"/opt/little-puddle/assets/character/{item['name']}.png"
                img.save(path, "PNG")
                print(f"  Saved: {path} ({img.size[0]}x{img.size[1]})")
                break
        else:
            print(f"  No image returned. Text: {response.text[:200] if response.text else 'none'}")
    except Exception as e:
        print(f"  Error: {e}")

print("\nDone! All expressions generated.")
