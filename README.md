# Premium Presentation Skill

An OpenClaw agent skill for building cinematic, narrated web presentations with Three.js particle backgrounds, GSAP audio-synced animations, and AI-generated assets.

## What It Does

Converts any content (PPTX, PDF, or raw text) into a premium interactive web presentation:

- 🌌 Three.js animated particle field + wireframe geometries
- 💫 GSAP audio-synced element animations (each element appears when narrator mentions it)
- 🎙️ AI voiceover generation (OpenRouter gpt-audio)
- 🖼️ AI background images per slide (Nano Banana 2 / Gemini Flash)
- 🎵 Background music support
- 📱 Responsive + iOS Safari compatible
- 📄 Single HTML file output — zero build step

## Quick Start

```bash
# 1. Extract content from PPTX
python3 scripts/extract_pptx.py presentation.pptx ./output

# 2. Edit slides.json (add narration scripts)

# 3. Generate voiceovers
python3 scripts/generate_voiceover.py ./output/slides.json ./output/audio/ --api-key $OPENROUTER_KEY

# 4. Generate backgrounds
python3 scripts/generate_backgrounds.py ./output/slides.json ./output/images/slides/ --api-key $OPENROUTER_KEY

# 5. Build HTML
python3 scripts/build_presentation.py ./output/slides.json ./output/ --brand-name "MyProduct" --brand-subtitle "Tagline"

# 6. Deploy (static files)
cp -r output/* /var/www/mysite/
```

## Requirements

- Python 3.8+
- ffmpeg + ffprobe
- OpenRouter API key (for voiceover + image generation)
- Optional: Replicate API key (for video generation + music)

## Installation as OpenClaw Skill

Copy to your skills directory:
```bash
cp -r premium-presentation ~/.agents/skills/
```

## Created By

**InnovateHub Inc.** — [innovatehub.ph](https://innovatehub.ph)

## License

MIT
