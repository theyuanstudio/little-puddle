#!/usr/bin/env python3
"""Generate a single speech audio file or batch from speech-manifest.json.

Usage:
  # Single word
  python3 generate-word.py "Butterfly" en vocab/en/butterfly.mp3
  python3 generate-word.py "蝴蝶" zh vocab/zh/butterfly.mp3

  # Batch from manifest (only generates missing files)
  python3 generate-word.py --manifest
"""

import azure.cognitiveservices.speech as speechsdk
import os, sys, json

SPEECH_KEY = os.environ.get("AZURE_SPEECH_KEY", "")
SPEECH_REGION = "eastus"
OUTPUT_DIR = "/opt/little-puddle/assets/audio"
MANIFEST_PATH = "/opt/little-puddle/speech-manifest.json"

VOICES = {
    "en": "en-US-AnaNeural",
    "zh": "zh-CN-XiaoxiaoNeural",
}


def get_synth(voice):
    config = speechsdk.SpeechConfig(subscription=SPEECH_KEY, region=SPEECH_REGION)
    config.set_speech_synthesis_output_format(
        speechsdk.SpeechSynthesisOutputFormat.Audio16Khz32KBitRateMonoMp3
    )
    config.speech_synthesis_voice_name = voice
    return speechsdk.SpeechSynthesizer(speech_config=config, audio_config=None)


def generate(text, lang, filename, force=False):
    filepath = os.path.join(OUTPUT_DIR, filename)
    if not force and os.path.exists(filepath) and os.path.getsize(filepath) > 0:
        return "skip"
    voice = VOICES.get(lang)
    if not voice:
        print(f"  Unknown language: {lang}")
        return "error"
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    synth = get_synth(voice)
    result = synth.speak_text_async(text).get()
    if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
        with open(filepath, 'wb') as f:
            f.write(result.audio_data)
        print(f"  {filename} ({len(result.audio_data)} bytes)")
        return "ok"
    else:
        print(f"  ERROR: {result.reason}")
        if result.cancellation_details:
            print(f"    {result.cancellation_details.error_details}")
        return "error"


def run_manifest():
    if not os.path.exists(MANIFEST_PATH):
        print(f"No manifest found at {MANIFEST_PATH}")
        sys.exit(1)
    with open(MANIFEST_PATH) as f:
        manifest = json.load(f)
    total = 0
    generated = 0
    skipped = 0
    errors = 0
    for entry in manifest:
        text = entry["text"]
        lang = entry["lang"]
        filename = entry["file"]
        total += 1
        result = generate(text, lang, filename)
        if result == "ok":
            generated += 1
        elif result == "skip":
            skipped += 1
        else:
            errors += 1
    print(f"\nDone: {generated} generated, {skipped} skipped (exist), {errors} errors, {total} total")


if __name__ == "__main__":
    if not SPEECH_KEY:
        print("Set AZURE_SPEECH_KEY environment variable")
        sys.exit(1)

    if len(sys.argv) == 2 and sys.argv[1] == "--manifest":
        run_manifest()
    elif len(sys.argv) == 4:
        text, lang, filename = sys.argv[1], sys.argv[2], sys.argv[3]
        generate(text, lang, filename, force=True)
    else:
        print(__doc__)
        sys.exit(1)
