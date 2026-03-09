#!/usr/bin/env python3
"""Build HTML presentation from slides.json + template."""
import sys, json, os, argparse, subprocess, re

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def get_audio_duration(path):
    """Get audio duration in seconds using ffprobe."""
    try:
        r = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
            capture_output=True, text=True, timeout=10
        )
        return float(r.stdout.strip())
    except:
        return 20.0

def build_slide_html(slide, dur):
    """Generate HTML for a single slide based on its type."""
    num = slide["number"]
    stype = slide.get("type", "content")
    title = slide.get("title", "")
    badge = slide.get("badge", "")
    items = slide.get("items", [])
    cards = slide.get("cards", [])
    steps = slide.get("steps", [])

    # Calculate timing: spread elements across 5%-82% of audio duration
    elem_count = [0]
    def t():
        idx = elem_count[0]
        start = dur * 0.05
        end = dur * 0.82
        step = (end - start) / max(15, 1)
        val = round(start + idx * step, 1)
        val = min(val, dur * 0.9)
        elem_count[0] += 1
        return val

    parts = [f'<div class="slide{"" if num > 1 else " active"}" data-s="{num}">']
    parts.append(f'<div class="slide-bg" data-bg="images/slides/bg_{num:02d}.jpg"></div>')
    parts.append('<div class="si">')

    if badge:
        parts.append(f'<div data-t="{t()}" class="anim badge pk">{badge}</div>')
    
    if stype == "hero":
        parts.append(f'<h1 data-t="{t()}" class="ht anim">{title}</h1>')
    else:
        parts.append(f'<h2 data-t="{t()}" class="st anim">{title}</h2>')
        parts.append(f'<div data-t="{t()}" class="dv anim"></div>')

    if stype == "comparison" and cards:
        parts.append('<div class="cr" style="display:flex;gap:24px;flex-wrap:wrap;justify-content:center;width:100%;max-width:900px">')
        for card in cards:
            parts.append(f'<div data-t="{t()}" class="cd anim-scale">')
            if card.get("badge"):
                parts.append(f'<div class="badge pk" style="margin-bottom:12px">{card["badge"]}</div>')
            parts.append(f'<h3 class="cn">{card.get("name", "")}</h3>')
            if card.get("price"):
                parts.append(f'<div class="pr">{card["price"]}</div>')
            for item in card.get("items", []):
                text = item if isinstance(item, str) else item.get("text", str(item))
                parts.append(f'<div class="bi">✅ <span>{text}</span></div>')
            parts.append('</div>')
        parts.append('</div>')

    elif stype == "steps" and steps:
        parts.append('<div style="display:flex;flex-direction:column;gap:12px;width:100%;max-width:700px">')
        for step in steps:
            icon = step.get("icon", "")
            parts.append(f'<div data-t="{t()}" class="stp anim-left"><span class="sn">{step["number"]}</span><span>{icon} {step["text"]}</span></div>')
        parts.append('</div>')

    elif items:
        parts.append('<div style="display:flex;flex-direction:column;gap:10px;width:100%;max-width:800px">')
        for item in items:
            icon = item.get("icon", "✅") if isinstance(item, dict) else "✅"
            text = item.get("text", str(item)) if isinstance(item, dict) else str(item)
            parts.append(f'<div data-t="{t()}" class="bi anim">{icon} <span>{text}</span></div>')
        parts.append('</div>')

    if stype == "video":
        parts.append(f'<div data-t="{t()}" class="anim-scale" style="width:100%;max-width:960px">')
        parts.append(f'<video id="slide-video" style="width:100%;border-radius:20px;border:2px solid rgba(168,85,247,0.2)" controls preload="auto" playsinline>')
        parts.append(f'<source src="{slide.get("video_src", "video.mp4")}" type="video/mp4">')
        parts.append('</video></div>')

    parts.append('</div></div>')
    return '\n'.join(parts)

def build(slides_path, output_dir, brand_name, brand_subtitle, logo, colors, font):
    with open(slides_path) as f:
        data = json.load(f)

    slides = data.get("slides", data) if isinstance(data, dict) else data
    
    # Read template
    template_path = os.path.join(SKILL_DIR, "assets", "template", "base.html")
    with open(template_path) as f:
        template = f.read()

    # Get audio durations
    audio_dir = os.path.join(output_dir, "audio")
    for slide in slides:
        num = slide["number"]
        mp3 = os.path.join(audio_dir, f"slide_{num:02d}.mp3")
        if os.path.exists(mp3):
            slide["audio_duration"] = get_audio_duration(mp3)
        else:
            slide["audio_duration"] = 20.0

    # Build slide HTML
    slides_html = "\n\n".join(
        f"<!-- S{s['number']} -->\n{build_slide_html(s, s['audio_duration'])}"
        for s in slides
    )

    # Build dots
    total = len(slides)
    dots_html = "\n".join(
        f'<div class="dot{" active" if i == 0 else ""}" onclick="goToSlide({i})"></div>'
        for i in range(total)
    )

    # Color parsing
    color_list = colors.split(",") if isinstance(colors, str) else colors
    color_vars = {
        "purple": color_list[0] if len(color_list) > 0 else "#a855f7",
        "pink": color_list[1] if len(color_list) > 1 else "#ec4899",
        "blue": color_list[2] if len(color_list) > 2 else "#3b82f6",
        "green": color_list[3] if len(color_list) > 3 else "#22c55e",
    }

    # Replace placeholders in template
    html = template
    html = html.replace("{{BRAND_NAME}}", brand_name)
    html = html.replace("{{BRAND_SUBTITLE}}", brand_subtitle)
    html = html.replace("{{LOGO}}", logo)
    html = html.replace("{{FONT}}", font)
    html = html.replace("{{TOTAL_SLIDES}}", str(total))
    html = html.replace("{{SLIDES_HTML}}", slides_html)
    html = html.replace("{{DOTS_HTML}}", dots_html)
    for k, v in color_vars.items():
        html = html.replace(f"{{{{COLOR_{k.upper()}}}}}", v)

    # Write output
    out_path = os.path.join(output_dir, "index.html")
    with open(out_path, "w") as f:
        f.write(html)

    print(f"✓ Built {total}-slide presentation → {out_path}")
    print(f"  Size: {os.path.getsize(out_path):,} bytes")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("slides", help="Path to slides.json")
    parser.add_argument("output", help="Output directory")
    parser.add_argument("--brand-name", default="Presentation")
    parser.add_argument("--brand-subtitle", default="")
    parser.add_argument("--logo", default="images/logo.jpg")
    parser.add_argument("--colors", default="#a855f7,#ec4899,#3b82f6,#22c55e")
    parser.add_argument("--font", default="Plus Jakarta Sans")
    args = parser.parse_args()
    build(args.slides, args.output, args.brand_name, args.brand_subtitle, args.logo, args.colors, args.font)
