#!/usr/bin/env python3
"""Build speech-manifest.json from all game audio requirements."""

import json

manifest = []

def add(text, lang, filename):
    manifest.append({"text": text, "lang": lang, "file": filename})

# Letters A-Z
for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
    add(letter, "en", f"letters/{letter.lower()}.mp3")

# Letter words ("A is for Apple")
LETTER_WORDS = {
    'A': 'Apple', 'B': 'Bear', 'C': 'Cat', 'D': 'Dog', 'E': 'Elephant',
    'F': 'Fish', 'G': 'Grapes', 'H': 'House', 'I': 'Ice cream', 'J': 'Jellyfish',
    'K': 'Kite', 'L': 'Lion', 'M': 'Moon', 'N': 'Nest', 'O': 'Orange',
    'P': 'Penguin', 'Q': 'Queen', 'R': 'Rainbow', 'S': 'Star', 'T': 'Tree',
    'U': 'Umbrella', 'V': 'Violin', 'W': 'Whale', 'X': 'Xylophone', 'Y': 'Yarn',
    'Z': 'Zebra'
}
for letter, word in LETTER_WORDS.items():
    add(f"{letter} is for {word}", "en", f"letter-words/{letter.lower()}.mp3")

# Numbers 1-100 (English)
for n in range(1, 101):
    add(str(n), "en", f"numbers/en/{n}.mp3")

# Numbers 1-100 (Chinese)
CN_DIGITS = ['零','一','二','三','四','五','六','七','八','九']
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
    add(cn, "zh", f"numbers/zh/{n}.mp3")

# Vocabulary — Colors
COLORS = [
    ('red', '红色'), ('blue', '蓝色'), ('green', '绿色'), ('yellow', '黄色'),
    ('purple', '紫色'), ('orange', '橙色'), ('pink', '粉色'), ('white', '白色'),
    ('black', '黑色'), ('brown', '棕色'),
]
for en, zh in COLORS:
    add(en.capitalize(), "en", f"vocab/en/{en}.mp3")
    add(zh, "zh", f"vocab/zh/{en}.mp3")

# Vocabulary — Animals
ANIMALS = [
    ('cat', '猫'), ('dog', '狗'), ('fish', '鱼'), ('bird', '鸟'),
    ('rabbit', '兔子'), ('horse', '马'), ('pig', '猪'), ('cow', '牛'),
    ('monkey', '猴子'), ('elephant', '大象'), ('tiger', '老虎'), ('panda', '熊猫'),
]
for en, zh in ANIMALS:
    add(en.capitalize(), "en", f"vocab/en/{en}.mp3")
    add(zh, "zh", f"vocab/zh/{en}.mp3")

# Vocabulary — Shapes
SHAPES = [
    ('circle', '圆形'), ('square', '正方形'), ('triangle', '三角形'),
    ('star', '星形'), ('heart', '心形'), ('diamond', '菱形'),
    ('moon', '月亮'), ('sun', '太阳'),
]
for en, zh in SHAPES:
    add(en.capitalize(), "en", f"vocab/en/{en}.mp3")
    add(zh, "zh", f"vocab/zh/{en}.mp3")

# Vocabulary — Food
FOOD = [
    ('apple', '苹果'), ('banana', '香蕉'), ('rice', '米饭'), ('noodles', '面条'),
    ('bread', '面包'), ('milk', '牛奶'), ('egg', '鸡蛋'), ('watermelon', '西瓜'),
    ('grape', '葡萄'), ('cake', '蛋糕'), ('pizza', '比萨'), ('ice cream', '冰淇淋'),
]
for en, zh in FOOD:
    slug = en.replace(' ', '-')
    add(en.capitalize(), "en", f"vocab/en/{slug}.mp3")
    add(zh, "zh", f"vocab/zh/{slug}.mp3")

# Vocabulary — Nature
NATURE = [
    ('flower', '花'), ('tree', '树'), ('rainbow', '彩虹'), ('cloud', '云'),
    ('wave', '波浪'), ('leaf', '叶子'), ('mushroom', '蘑菇'), ('sunflower', '向日葵'),
]
for en, zh in NATURE:
    add(en.capitalize(), "en", f"vocab/en/{en}.mp3")
    add(zh, "zh", f"vocab/zh/{en}.mp3")

# First Letter words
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
    add(word.capitalize(), "en", f"vocab/en/{slug}.mp3")

# Count & Tap objects
COUNT_OBJECTS = [
    'apples', 'oranges', 'lemons', 'strawberries', 'blueberries', 'bananas',
    'cats', 'dogs', 'frogs', 'bees', 'butterflies', 'ladybugs',
    'flowers', 'sunflowers', 'stars', 'gems', 'balloons', 'cookies',
    'cupcakes', 'hearts', 'fish', 'ducks', 'beetles',
]
for obj in COUNT_OBJECTS:
    add(f"How many {obj}?", "en", f"vocab/en/how-many-{obj}.mp3")

# Chinese Radicals
RADICALS = [
    ('口', 'mouth'), ('日', 'sun'), ('月', 'moon'), ('木', 'tree'),
    ('水', 'water'), ('火', 'fire'), ('土', 'earth'), ('人', 'person'),
    ('大', 'big'), ('小', 'small'), ('山', 'mountain'), ('女', 'woman'),
    ('子', 'child'), ('心', 'heart'), ('手', 'hand'),
]
for char, meaning in RADICALS:
    add(char, "zh", f"radicals/{char}.mp3")
    add(f"means {meaning}", "en", f"radicals/{char}-meaning.mp3")

COMBOS = ['品', '明', '林', '森', '淼', '江', '炎', '灾', '圭', '地',
          '从', '休', '天', '因', '尖', '岩', '好', '妈', '思', '性', '打', '把']
for char in COMBOS:
    add(char, "zh", f"radicals/{char}.mp3")

# Character Tracing
TRACE_CHARS = '一二三四五六七八九十大小上下左右中人口日月火水木金土山川田'
for char in TRACE_CHARS:
    add(char, "zh", f"chars/{char}.mp3")

# Deduplicate by filename (keep first)
seen = set()
deduped = []
for entry in manifest:
    if entry["file"] not in seen:
        seen.add(entry["file"])
        deduped.append(entry)

with open("/opt/little-puddle/speech-manifest.json", "w") as f:
    json.dump(deduped, f, ensure_ascii=False, indent=2)

print(f"Manifest written: {len(deduped)} entries")
