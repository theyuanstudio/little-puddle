#!/usr/bin/env python3
"""Generate 12 new Little Puddle character expressions."""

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

ref_img = Image.open("/opt/little-puddle/assets/character/happy.png")

EXPRESSIONS = [
    {
        "name": "proud",
        "desc": "Standing tall with eyes closed in satisfaction, chin slightly raised. A subtle glow/aura around. Confident and accomplished. Small sparkles floating nearby.",
    },
    {
        "name": "clapping",
        "desc": "Two small round arms/flippers clapping together in front. Big happy smile, eyes bright. Enthusiastic applause. Small clap effect lines between hands.",
    },
    {
        "name": "pointing",
        "desc": "One small arm/flipper extended to the right, pointing at something. Eyes looking in the pointing direction. Mouth in a small excited 'o'. Helpful guide pose.",
    },
    {
        "name": "curious",
        "desc": "Head tilted to one side, one eyebrow raised higher than the other. Big round eyes looking with wonder. Small sparkle near eye. Inquisitive and interested.",
    },
    {
        "name": "determined",
        "desc": "Slight frown of concentration, eyebrows angled inward showing focus. One small fist raised. Intense but cute determination. Small flame effect nearby.",
    },
    {
        "name": "dancing",
        "desc": "Bouncing with joy, slight tilt to one side, eyes are happy crescents. Small musical notes floating around. Rhythmic happy movement. One arm up celebrating.",
    },
    {
        "name": "reading",
        "desc": "Looking downward at a tiny book held with small arms. Focused gentle expression with slightly squinted eyes. Studious but adorable. Small glasses optional.",
    },
    {
        "name": "peeking",
        "desc": "Half hidden behind something (only top half visible), peeking over with wide curious eyes. Leaf sticking up above. Playful hide-and-seek pose. Mischievous.",
    },
    {
        "name": "yawning",
        "desc": "Big open yawn mouth, eyes squeezed shut, one small arm covering mouth. A tiny 'zzz' starting to appear. Sleepy but adorable. Leaf drooping slightly.",
    },
    {
        "name": "winking",
        "desc": "One eye closed in a wink, the other eye open and bright. Cheeky smile, tongue barely sticking out. A small star near the winking eye. Playful and knowing.",
    },
    {
        "name": "celebrating",
        "desc": "Arms raised high above head, huge grin, eyes sparkling with joy. Confetti and stars around. Party mode! Maximum happiness and celebration energy.",
    },
    {
        "name": "confused",
        "desc": "Swirl marks above head, eyes looking in slightly different directions. Small wavy mouth showing uncertainty. Question marks floating. Puzzled but still cute.",
    },
]

os.makedirs("/opt/little-puddle/assets/character", exist_ok=True)

for item in EXPRESSIONS:
    out_path = f"/opt/little-puddle/assets/character/{item['name']}.png"
    if os.path.exists(out_path) and not out_path.endswith('.svg'):
        # skip SVGs we created earlier, regenerate as PNG
        pass
    print(f"Generating '{item['name']}'...")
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
                # Keep RGBA for transparent background
                if img.mode != "RGBA":
                    img = img.convert("RGBA")
                img.save(out_path, "PNG")
                print(f"  Saved: {out_path} ({img.size[0]}x{img.size[1]})")
                break
        else:
            print(f"  No image returned. Text: {response.text[:200] if response.text else 'none'}")
    except Exception as e:
        print(f"  Error: {e}")

print("\nDone! All new expressions generated.")
