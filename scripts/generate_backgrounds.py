#!/usr/bin/env python3
"""Generate dark atmospheric AI backgrounds per slide using Nano Banana 2."""
import sys, json, os, base64, argparse, time

def generate(slides_path, output_dir, api_key, model="google/gemini-3.1-flash-image-preview"):
    import requests
    os.makedirs(output_dir, exist_ok=True)

    with open(slides_path) as f:
        data = json.load(f)

    slides = data.get("slides", data) if isinstance(data, dict) else data

    for slide in slides:
        num = slide["number"]
        outpath = os.path.join(output_dir, f"bg_{num:02d}.jpg")

        if os.path.exists(outpath):
            print(f"  Slide {num:02d}: exists, skip")
            continue

        title = slide.get("title", f"Slide {num}")
        stype = slide.get("type", "content")

        # Build theme from slide content
        items_text = " ".join([i.get("text", "") for i in slide.get("items", [])][:3])
        theme = f"{title}. {items_text}".strip()

        prompt = (
            f"Generate a very dark, atmospheric, minimal 16:9 background image. "
            f"Ultra subtle, mostly dark with gentle color hints. "
            f"This is a BACKGROUND — it must be dark enough for white text to be readable on top. "
            f"Style: premium, cinematic. Theme: {theme}"
        )

        print(f"  Slide {num:02d}:", end=" ", flush=True)
        try:
            resp = requests.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
                json={
                    "model": model,
                    "messages": [{"role": "user", "content": prompt}],
                    "modalities": ["image", "text"]
                },
                timeout=120
            )
            data = resp.json()
            images = data.get("choices", [{}])[0].get("message", {}).get("images", [])

            if images:
                url = images[0].get("image_url", {}).get("url", "")
                if url.startswith("data:"):
                    _, b64 = url.split(",", 1)
                    img = base64.b64decode(b64)
                    with open(outpath, "wb") as f:
                        f.write(img)
                    print(f"✓ {len(img):,} bytes")
                else:
                    print("✗ no data url")
            else:
                print("✗ no images returned")
        except Exception as e:
            print(f"✗ {e}")
        time.sleep(1.5)

    print(f"\n✓ Done! Backgrounds in {output_dir}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("slides", help="Path to slides.json")
    parser.add_argument("output", help="Output images directory")
    parser.add_argument("--api-key", required=True)
    parser.add_argument("--model", default="google/gemini-3.1-flash-image-preview")
    args = parser.parse_args()
    generate(args.slides, args.output, args.api_key, args.model)
