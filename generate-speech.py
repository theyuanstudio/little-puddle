#!/usr/bin/env python3
"""Generate all speech audio files for Little Puddle games using Azure Speech."""

import azure.cognitiveservices.speech as speechsdk
import os, time

SPEECH_KEY = os.environ.get("AZURE_SPEECH_KEY", "")
SPEECH_REGION = "eastus"
EN_VOICE = "en-US-AnaNeural"      # Young female, great for kids
ZH_VOICE = "zh-CN-XiaoxiaoNeural" # Young female, natural Mandarin

OUTPUT_DIR = "/opt/little-puddle/assets/audio"

config = speechsdk.SpeechConfig(subscription=SPEECH_KEY, region=SPEECH_REGION)
config.set_speech_synthesis_output_format(speechsdk.SpeechSynthesisOutputFormat.Audio16Khz32KBitRateMonoMp3)


def speak(text, voice, filename):
    """Generate an MP3 file from text using Azure Speech."""
    filepath = os.path.join(OUTPUT_DIR, filename)
    if os.path.exists(filepath) and os.path.getsize(filepath) > 0:
        return  # skip if already generated
    config.speech_synthesis_voice_name = voice
    synth = speechsdk.SpeechSynthesizer(speech_config=config, audio_config=None)
    result = synth.speak_text_async(text).get()
    if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'wb') as f:
            f.write(result.audio_data)
        print(f"  {filename} ({len(result.audio_data)} bytes)")
    else:
        print(f"  ERROR {filename}: {result.reason}")
        if result.cancellation_details:
            print(f"    {result.cancellation_details.error_details}")


def speak_ssml(ssml, filename):
    """Generate an MP3 file from SSML."""
    filepath = os.path.join(OUTPUT_DIR, filename)
    if os.path.exists(filepath) and os.path.getsize(filepath) > 0:
        return
    synth = speechsdk.SpeechSynthesizer(speech_config=config, audio_config=None)
    result = synth.speak_ssml_async(ssml).get()
    if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'wb') as f:
            f.write(result.audio_data)
        print(f"  {filename} ({len(result.audio_data)} bytes)")
    else:
        print(f"  ERROR {filename}: {result.reason}")
        if result.cancellation_details:
            print(f"    {result.cancellation_details.error_details}")


# ============================================================
# 1. LETTERS (A-Z) — for Letter Listen, Letter Trace
# ============================================================
print("\n=== Letters A-Z (English) ===")
os.makedirs(f"{OUTPUT_DIR}/letters", exist_ok=True)
for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
    speak(letter, EN_VOICE, f"letters/{letter.lower()}.mp3")

# ============================================================
# 2. LETTER WORDS — for Letter Trace ("A is for Apple")
# ============================================================
print("\n=== Letter Words (English) ===")
os.makedirs(f"{OUTPUT_DIR}/letter-words", exist_ok=True)
LETTER_WORDS = {
    'A': 'Apple', 'B': 'Bear', 'C': 'Cat', 'D': 'Dog', 'E': 'Elephant',
    'F': 'Fish', 'G': 'Grapes', 'H': 'House', 'I': 'Ice cream', 'J': 'Jellyfish',
    'K': 'Kite', 'L': 'Lion', 'M': 'Moon', 'N': 'Nest', 'O': 'Orange',
    'P': 'Penguin', 'Q': 'Queen', 'R': 'Rainbow', 'S': 'Star', 'T': 'Tree',
    'U': 'Umbrella', 'V': 'Violin', 'W': 'Whale', 'X': 'Xylophone', 'Y': 'Yarn',
    'Z': 'Zebra'
}
for letter, word in LETTER_WORDS.items():
    speak(f"{letter} is for {word}", EN_VOICE, f"letter-words/{letter.lower()}.mp3")

# ============================================================
# 3. NUMBERS 1-100 (English)
# ============================================================
print("\n=== Numbers 1-100 (English) ===")
os.makedirs(f"{OUTPUT_DIR}/numbers/en", exist_ok=True)
for n in range(1, 101):
    speak(str(n), EN_VOICE, f"numbers/en/{n}.mp3")

# ============================================================
# 4. NUMBERS 1-100 (Chinese)
# ============================================================
print("\n=== Numbers 1-100 (Chinese) ===")
os.makedirs(f"{OUTPUT_DIR}/numbers/zh", exist_ok=True)

CN_DIGITS = ['零', '一', '二', '三', '四', '五', '六', '七', '八', '九']
def num_to_chinese(n):
    if n <= 10:
        return ['零','一','二','三','四','五','六','七','八','九','十'][n]
    if n < 20:
        return '十' + (CN_DIGITS[n - 10] if n > 10 else '')
    tens = n // 10
    ones = n % 10
    s = CN_DIGITS[tens] + '十'
    if ones > 0:
        s += CN_DIGITS[ones]
    return s

for n in range(1, 101):
    cn = num_to_chinese(n) if n < 100 else '一百'
    speak(cn, ZH_VOICE, f"numbers/zh/{n}.mp3")

# ============================================================
# 5. VOCABULARY — Colors (EN + CN)
# ============================================================
print("\n=== Colors ===")
os.makedirs(f"{OUTPUT_DIR}/vocab/en", exist_ok=True)
os.makedirs(f"{OUTPUT_DIR}/vocab/zh", exist_ok=True)
COLORS = [
    ('red', '红色'), ('blue', '蓝色'), ('green', '绿色'), ('yellow', '黄色'),
    ('purple', '紫色'), ('orange', '橙色'), ('pink', '粉色'), ('white', '白色'),
    ('black', '黑色'), ('brown', '棕色'),
]
for en, zh in COLORS:
    speak(en.capitalize(), EN_VOICE, f"vocab/en/{en}.mp3")
    speak(zh, ZH_VOICE, f"vocab/zh/{en}.mp3")

# ============================================================
# 6. VOCABULARY — Animals (EN + CN)
# ============================================================
print("\n=== Animals ===")
ANIMALS = [
    ('cat', '猫'), ('dog', '狗'), ('fish', '鱼'), ('bird', '鸟'),
    ('rabbit', '兔子'), ('horse', '马'), ('pig', '猪'), ('cow', '牛'),
    ('monkey', '猴子'), ('elephant', '大象'), ('tiger', '老虎'), ('panda', '熊猫'),
]
for en, zh in ANIMALS:
    speak(en.capitalize(), EN_VOICE, f"vocab/en/{en}.mp3")
    speak(zh, ZH_VOICE, f"vocab/zh/{en}.mp3")

# ============================================================
# 7. VOCABULARY — Shapes (EN + CN)
# ============================================================
print("\n=== Shapes ===")
SHAPES = [
    ('circle', '圆形'), ('square', '正方形'), ('triangle', '三角形'),
    ('star', '星形'), ('heart', '心形'), ('diamond', '菱形'),
    ('moon', '月亮'), ('sun', '太阳'),
]
for en, zh in SHAPES:
    speak(en.capitalize(), EN_VOICE, f"vocab/en/{en}.mp3")
    speak(zh, ZH_VOICE, f"vocab/zh/{en}.mp3")

# ============================================================
# 8. VOCABULARY — Food (EN + CN)
# ============================================================
print("\n=== Food ===")
FOOD = [
    ('apple', '苹果'), ('banana', '香蕉'), ('rice', '米饭'), ('noodles', '面条'),
    ('bread', '面包'), ('milk', '牛奶'), ('egg', '鸡蛋'), ('watermelon', '西瓜'),
    ('grape', '葡萄'), ('cake', '蛋糕'), ('pizza', '比萨'), ('ice cream', '冰淇淋'),
]
for en, zh in FOOD:
    slug = en.replace(' ', '-')
    speak(en.capitalize(), EN_VOICE, f"vocab/en/{slug}.mp3")
    speak(zh, ZH_VOICE, f"vocab/zh/{slug}.mp3")

# ============================================================
# 9. VOCABULARY — Nature (EN + CN) — Memory Match
# ============================================================
print("\n=== Nature ===")
NATURE = [
    ('flower', '花'), ('tree', '树'), ('rainbow', '彩虹'), ('cloud', '云'),
    ('wave', '波浪'), ('leaf', '叶子'), ('mushroom', '蘑菇'), ('sunflower', '向日葵'),
]
for en, zh in NATURE:
    speak(en.capitalize(), EN_VOICE, f"vocab/en/{en}.mp3")
    speak(zh, ZH_VOICE, f"vocab/zh/{en}.mp3")

# ============================================================
# 10. FIRST LETTER words (EN only)
# ============================================================
print("\n=== First Letter Words ===")
FIRST_LETTER_WORDS = [
    'airplane', 'ant', 'bear', 'banana', 'bird', 'cat', 'cake', 'carrot',
    'dog', 'dinosaur', 'door', 'egg', 'elephant', 'eye', 'frog', 'fish',
    'flag', 'grape', 'gorilla', 'gift', 'house', 'horse', 'heart',
    'ice cream', 'island', 'juice', 'jellyfish', 'kite', 'king', 'koala',
    'lion', 'lemon', 'light', 'moon', 'monkey', 'mushroom', 'nut', 'notebook',
    'octopus', 'orange', 'owl', 'pig', 'penguin', 'peach', 'queen', 'question',
    'rainbow', 'rabbit', 'rocket', 'star', 'snake', 'sun', 'turtle', 'tree',
    'train', 'umbrella', 'unicorn', 'violin', 'volcano', 'whale', 'watermelon',
    'worm', 'xylophone', 'yarn', 'zebra',
]
for word in FIRST_LETTER_WORDS:
    slug = word.replace(' ', '-')
    speak(word.capitalize(), EN_VOICE, f"vocab/en/{slug}.mp3")

# ============================================================
# 11. COUNT & TAP objects (EN)
# ============================================================
print("\n=== Count & Tap Objects ===")
COUNT_OBJECTS = [
    'apples', 'oranges', 'lemons', 'strawberries', 'blueberries', 'bananas',
    'cats', 'dogs', 'frogs', 'bees', 'butterflies', 'ladybugs',
    'flowers', 'sunflowers', 'stars', 'gems', 'balloons', 'cookies',
    'cupcakes', 'hearts', 'fish', 'ducks', 'beetles',
]
for obj in COUNT_OBJECTS:
    speak(f"How many {obj}?", EN_VOICE, f"vocab/en/how-many-{obj}.mp3")

# ============================================================
# 12. CHINESE RADICALS
# ============================================================
print("\n=== Chinese Radicals ===")
os.makedirs(f"{OUTPUT_DIR}/radicals", exist_ok=True)
RADICALS = [
    ('口', 'mouth'), ('日', 'sun'), ('月', 'moon'), ('木', 'tree'),
    ('水', 'water'), ('火', 'fire'), ('土', 'earth'), ('人', 'person'),
    ('大', 'big'), ('小', 'small'), ('山', 'mountain'), ('女', 'woman'),
    ('子', 'child'), ('心', 'heart'), ('手', 'hand'),
]
for char, meaning in RADICALS:
    speak(char, ZH_VOICE, f"radicals/{char}.mp3")
    speak(f"means {meaning}", EN_VOICE, f"radicals/{char}-meaning.mp3")

# Radical combination characters
COMBOS = ['品', '明', '林', '森', '淼', '江', '炎', '灾', '圭', '地',
          '从', '休', '天', '因', '尖', '岩', '好', '妈', '思', '性', '打', '把']
for char in COMBOS:
    speak(char, ZH_VOICE, f"radicals/{char}.mp3")

# ============================================================
# 13. CHARACTER TRACING — Chinese characters
# ============================================================
print("\n=== Character Tracing ===")
os.makedirs(f"{OUTPUT_DIR}/chars", exist_ok=True)
TRACE_CHARS = '一二三四五六七八九十大小上下左右中人口日月火水木金土山川田'
for char in TRACE_CHARS:
    speak(char, ZH_VOICE, f"chars/{char}.mp3")

print(f"\n=== DONE ===")
total = sum(len(files) for _, _, files in os.walk(OUTPUT_DIR))
print(f"Total audio files: {total}")
print(f"Output: {OUTPUT_DIR}/")
