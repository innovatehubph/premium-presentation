---
name: premium-presentation
description: >
  Build premium interactive web presentations with Three.js particle backgrounds,
  GSAP audio-synced animations, AI-generated slide backgrounds, and voiceover narration.
  Use when the user wants to: create a presentation, build a slide deck, make an interactive
  slideshow, convert a PPTX/PDF to a web presentation, build a narrated presentation,
  create a product presentation, build a sales deck, make a training presentation,
  or generate any multi-slide interactive web experience with voiceover and animations.
  Single HTML file output — zero build step, universal compatibility, easy to edit and deploy.
---

# Premium Presentation Builder

Build cinematic, narrated web presentations from content (PPTX, PDF, or raw text).
Single HTML file with Three.js + GSAP — no build tools, no frameworks, no dependencies beyond CDN.

## Architecture

```
output/
├── index.html          # Single-file presentation (all CSS/JS inline)
├── audio/              # Per-slide voiceovers + background music
│   ├── slide_01.mp3 ... slide_NN.mp3
│   └── bgmusic.mp3
├── images/
│   ├── slides/         # AI-generated dark backgrounds per slide
│   │   ├── bg_01.jpg ... bg_NN.jpg
│   │   └── slide_01.png ... (original slides if from PPTX)
│   ├── logo.jpg        # Brand logo
│   └── *.png           # Reference images (guides, posters, etc.)
├── docs/               # Downloadable source files (PPTX, PDFs)
└── *.mp4               # Optional video assets
```

## Pipeline (6 steps)

### Step 1: Extract Content

From PPTX:
```bash
python3 SKILL_DIR/scripts/extract_pptx.py <input.pptx> <output_dir>
```
Extracts slide text + images. Output: `slides.json` with per-slide `title`, `content` (array of bullet points), `type` (hero|content|comparison|steps|faq|summary|video|cta).

From PDF: Use `pdftotext` or the `pdf` tool to extract text, then structure into `slides.json`.

From raw text: Create `slides.json` manually matching the schema in `references/slides-schema.md`.

### Step 2: Generate Voiceovers

For each slide, generate narration audio using `openai/gpt-audio` via OpenRouter:

```bash
python3 SKILL_DIR/scripts/generate_voiceover.py <slides.json> <output_dir/audio/> \
  --api-key <OPENROUTER_KEY> \
  --voice coral \
  --language taglish  # or "english", "filipino"
```

Key rules (read `references/voiceover-rules.md`):
- System prompt must enforce word-for-word reading (no improvisation)
- No greetings ("hello", "let's start") unless contextually needed
- Smooth transition hints between slides
- Each slide is a separate MP3

For background music, use `elevenlabs/music` on Replicate or any instrumental track. Bake volume down to 15% before deployment.

### Step 3: Generate Slide Backgrounds

Generate dark, atmospheric AI backgrounds per slide using Nano Banana 2:

```bash
python3 SKILL_DIR/scripts/generate_backgrounds.py <slides.json> <output_dir/images/slides/> \
  --api-key <OPENROUTER_KEY> \
  --model google/gemini-3.1-flash-image-preview
```

Each prompt follows: "Very dark, atmospheric, minimal 16:9 background. Ultra subtle, mostly dark with gentle color hints. Dark enough for white text on top. Theme: {slide_theme}"

### Step 4: Build HTML

Generate the single-file HTML presentation:

```bash
python3 SKILL_DIR/scripts/build_presentation.py <slides.json> <output_dir/> \
  --brand-name "ProductName" \
  --brand-subtitle "Tagline Here" \
  --logo images/logo.jpg \
  --colors purple,pink,blue,green \
  --font "Plus Jakarta Sans"
```

This reads `assets/template/base.html` and injects slide content. The template includes:

**Three.js background** (see `references/threejs-config.md`):
- Particle field (800 desktop / 200 mobile)
- 5 wireframe geometries (icosahedron, octahedron, torus, dodecahedron, tetrahedron)
- Connection lines between nearby particles
- Light rays (desktop only)
- Camera sway + particle pulse on transitions

**GSAP audio-synced animations**:
- Each element gets `data-t="X.X"` (seconds into audio when it appears)
- Timings auto-calculated: spread across 5%–82% of audio duration
- Animation styles per element type:
  - Badges → elastic pop (scale 0→1)
  - Bullets → slide from left
  - Cards → bounce with back.out
  - Steps → cascade from left
  - Titles → spring from bottom
  - Dividers → scaleX from left
- Manual navigation without autoplay → all elements show instantly

**UI/UX features**:
- Auto-hiding controls (4s inactivity)
- Active dot = pill shape
- Cards with animated gradient border
- Glassmorphism (blur + saturate)
- Lightbox for reference images with download
- Source file downloads panel in topbar
- Responsive: 768px + 480px breakpoints

**iOS Safari compatibility** (critical):
- `-webkit-backdrop-filter` on ALL blur elements
- `-webkit-background-clip` for gradient text
- Lazy-load backgrounds (only current + adjacent)
- Reduced particles/lines on mobile
- `powerPreference: 'low-power'` on mobile
- WebGL fallback check
- `playsinline` on all video elements

### Step 5: Deploy

```bash
# Copy to web root
cp -r output/* /var/www/your-site/
chown -R www-data:www-data /var/www/your-site/

# Nginx config (see references/nginx-config.md)
```

Or push to GitHub Pages / Netlify / Vercel — it's static files.

### Step 6: Iterate

Common adjustments:
- Edit slide text directly in `index.html` (search for `data-s="N"`)
- Regenerate single voiceover: re-run generate_voiceover.py with `--slides 5` flag
- Change colors: edit CSS variables at top of `index.html`
- Add/remove slides: update slides.json and re-run build

## Slide Types

The template supports these slide types (see `references/slide-types.md`):

| Type | Layout | Use For |
|------|--------|---------|
| `hero` | Centered logo + title + subtitle | Opening slide |
| `content` | Title + bullet list | Information slides |
| `comparison` | Two cards side by side | Product comparison |
| `steps` | Numbered step items | Process/how-to |
| `features` | Icon grid or bullet list | Feature highlights |
| `faq` | Q&A bullet items | FAQ sections |
| `summary` | Two cards with key data | Recap slides |
| `cta` | Big centered call-to-action | Closing slide |
| `video` | Embedded video player | Video content |

## Customization

### Colors
Edit CSS `:root` variables. Default brand palette:
```css
--purple:#a855f7; --pink:#ec4899; --blue:#3b82f6; --green:#22c55e;
```

### Three.js intensity
See `references/threejs-config.md` for particle count, geometry opacity, connection threshold tuning.

### Voice
Default: `coral` via `openai/gpt-audio`. Alternatives: any OpenAI TTS voice, or ElevenLabs voices via `references/elevenlabs-config.md`.

### Background images
Adjust opacity in CSS: `.slide.active .slide-bg{opacity:0.18}` — lower = more subtle.

## File References

- `references/slides-schema.md` — JSON schema for slides.json
- `references/slide-types.md` — Detailed HTML patterns for each slide type
- `references/voiceover-rules.md` — TTS prompt engineering rules
- `references/threejs-config.md` — Three.js parameter tuning
- `references/nginx-config.md` — Nginx deployment config
- `references/ios-safari.md` — iOS compatibility checklist
- `assets/template/base.html` — HTML template with all CSS/JS
