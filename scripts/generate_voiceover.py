#!/usr/bin/env python3
"""Generate voiceover audio for each slide using OpenRouter gpt-audio."""
import sys, json, os, base64, struct, wave, subprocess, argparse, time

SYSTEM_PROMPT = """You are a professional voice-over artist. Read ONLY the following script word-for-word.
Do NOT add any extra words, greetings, commentary, or improvisation.
Do NOT say "hello", "let's start", "let's begin", or any opening/closing remarks unless explicitly in the script.
Read naturally with proper pacing and emphasis."""

def generate(slides_path, output_dir, api_key, voice="coral", language="taglish", slide_nums=None):
    import requests
    os.makedirs(output_dir, exist_ok=True)

    with open(slides_path) as f:
        data = json.load(f)

    slides = data.get("slides", data) if isinstance(data, dict) else data

    for slide in slides:
        num = slide["number"]
        if slide_nums and num not in slide_nums:
            continue

        narration_key = "narration_en" if language == "english" else "narration"
        script = slide.get(narration_key, slide.get("narration", ""))
        if not script:
            print(f"  Slide {num:02d}: no narration, skip")
            continue

        mp3_path = os.path.join(output_dir, f"slide_{num:02d}.mp3")
        if os.path.exists(mp3_path) and not slide_nums:
            print(f"  Slide {num:02d}: exists, skip")
            continue

        print(f"  Slide {num:02d}:", end=" ", flush=True)
        try:
            resp = requests.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
                json={
                    "model": "openai/gpt-audio",
                    "messages": [
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": f"Read this script:\n\n{script}"}
                    ],
                    "modalities": ["audio"],
                    "audio": {"voice": voice, "format": "pcm16"}
                },
                timeout=120
            )
            data = resp.json()
            audio_b64 = data["choices"][0]["message"]["audio"]["data"]
            pcm = base64.b64decode(audio_b64)

            # PCM16 → WAV
            wav_path = mp3_path.replace(".mp3", ".wav")
            with wave.open(wav_path, "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(24000)
                wf.writeframes(pcm)

            # WAV → MP3
            subprocess.run(["ffmpeg", "-y", "-i", wav_path, "-b:a", "128k", mp3_path],
                         capture_output=True, timeout=30)
            os.remove(wav_path)

            size = os.path.getsize(mp3_path)
            print(f"✓ {size:,} bytes")
        except Exception as e:
            print(f"✗ {e}")
        time.sleep(1)

    print(f"\n✓ Done! Audio in {output_dir}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("slides", help="Path to slides.json")
    parser.add_argument("output", help="Output audio directory")
    parser.add_argument("--api-key", required=True)
    parser.add_argument("--voice", default="coral")
    parser.add_argument("--language", default="taglish", choices=["taglish", "english", "filipino"])
    parser.add_argument("--slides", dest="slide_nums", help="Comma-separated slide numbers to regenerate")
    args = parser.parse_args()

    nums = [int(n) for n in args.slide_nums.split(",")] if args.slide_nums else None
    generate(args.slides, args.output, args.api_key, args.voice, args.language, nums)
