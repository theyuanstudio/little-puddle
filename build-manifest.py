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
    'airplane', 'ant', 'bear', 'banana', 'bird', 'cat', 'cake', 'carrot', 'zap', 'x-ray', 'yum',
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

# Sound Safari — new animals not already in vocab
SAFARI_NEW = [
    ('frog', '青蛙'), ('lion', '狮子'), ('bear', '熊'), ('fox', '狐狸'),
]
for en, zh in SAFARI_NEW:
    add(en.capitalize(), "en", f"vocab/en/{en}.mp3")
    add(zh, "zh", f"vocab/zh/{en}.mp3")

# Rhyme Time — rhyme words
RHYME_WORDS = [
    'hat', 'log', 'car', 'spoon', 'snake', 'box', 'train', 'chair',
    'goat', 'ring', 'mug', 'wig', 'pen', 'hen', 'bug', 'pig',
    'boat', 'king', 'frog', 'rain', 'bear', 'fox', 'cake', 'bee',
    'star', 'moon', 'cat', 'dog',
]
for word in RHYME_WORDS:
    add(word.capitalize(), "en", f"vocab/en/{word}.mp3")

# Big & Small — comparison words and new objects
BIG_SMALL_WORDS_EN = [
    ('bigger', None), ('smaller', None),
    ('sprout', None), ('bus', None), ('rock', None), ('earth', None),
    ('tent', None), ('dinosaur', None), ('lizard', None), ('ocean', None),
    ('drop', None), ('squirrel', None), ('strawberry', None), ('eagle', None),
    ('crocodile', None), ('pine tree', None), ('giraffe', None), ('ant', None),
    ('mountain', None),
]
for word, _ in BIG_SMALL_WORDS_EN:
    slug = word.replace(' ', '-')
    add(word.capitalize(), "en", f"vocab/en/{slug}.mp3")

# Big & Small — Chinese words
BIG_SMALL_WORDS_ZH = [
    ('ant', '蚂蚁'), ('sprout', '芽'), ('bus', '公共汽车'), ('rock', '石头'),
    ('earth', '地球'), ('tent', '帐篷'), ('dinosaur', '恐龙'), ('lizard', '蜥蜴'),
    ('ocean', '海洋'), ('drop', '水滴'), ('squirrel', '松鼠'), ('strawberry', '草莓'),
    ('eagle', '鹰'), ('crocodile', '鳄鱼'), ('pine tree', '松树'), ('giraffe', '长颈鹿'),
    ('mountain', '山'),
]
for en, zh in BIG_SMALL_WORDS_ZH:
    slug = en.replace(' ', '-')
    add(zh, "zh", f"vocab/zh/{slug}.mp3")

# Big & Small — prompts
add("Which is bigger?", "en", "vocab/en/which-is-bigger.mp3")
add("Which is smaller?", "en", "vocab/en/which-is-smaller.mp3")
add("哪个更大？", "zh", "vocab/zh/which-is-bigger.mp3")
add("哪个更小？", "zh", "vocab/zh/which-is-smaller.mp3")

# Odd One Out — no new words needed (uses emoji only)

# Body Parts
BODY_PARTS = [
    ('head', '头'), ('eyes', '眼睛'), ('nose', '鼻子'), ('mouth', '嘴巴'),
    ('ear', '耳朵'), ('hand', '手'), ('foot', '脚'), ('arm', '手臂'),
    ('leg', '腿'), ('chest', '胸'), ('tooth', '牙齿'), ('tongue', '舌头'),
]
for en, zh in BODY_PARTS:
    add(en.capitalize(), "en", f"vocab/en/{en}.mp3")
    add(zh, "zh", f"vocab/zh/{en}.mp3")

# Color Mix — gray and light blue
add("Gray", "en", "vocab/en/gray.mp3")
add("灰色", "zh", "vocab/zh/gray.mp3")
add("Light Blue", "en", "vocab/en/light-blue.mp3")
add("浅蓝色", "zh", "vocab/zh/light-blue.mp3")

# Shape Sort — oval, rectangle
add("Oval", "en", "vocab/en/oval.mp3")
add("椭圆形", "zh", "vocab/zh/oval.mp3")
add("Rectangle", "en", "vocab/en/rectangle.mp3")
add("长方形", "zh", "vocab/zh/rectangle.mp3")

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
