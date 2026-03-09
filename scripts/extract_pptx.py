#!/usr/bin/env python3
"""Extract slides from PPTX into slides.json + images."""
import sys, json, os

def extract(pptx_path, output_dir):
    try:
        from pptx import Presentation
    except ImportError:
        os.system("pip install --break-system-packages python-pptx 2>/dev/null")
        from pptx import Presentation

    os.makedirs(output_dir, exist_ok=True)
    os.makedirs(os.path.join(output_dir, "images", "slides"), exist_ok=True)

    prs = Presentation(pptx_path)
    slides = []

    for i, slide in enumerate(prs.slides, 1):
        texts = []
        title = ""
        for shape in slide.shapes:
            if shape.has_text_frame:
                for para in shape.text_frame.paragraphs:
                    text = para.text.strip()
                    if text:
                        if not title and (shape.shape_type == 13 or hasattr(shape, "is_title")):
                            title = text
                        else:
                            texts.append(text)
            # Extract images
            if shape.shape_type == 13:  # Picture
                try:
                    img = shape.image
                    ext = img.content_type.split("/")[-1]
                    if ext == "jpeg": ext = "jpg"
                    img_path = os.path.join(output_dir, "images", "slides", f"slide_{i:02d}.{ext}")
                    with open(img_path, "wb") as f:
                        f.write(img.blob)
                except Exception:
                    pass

        if not title and texts:
            title = texts.pop(0)

        # Auto-detect slide type
        slide_type = "content"
        if i == 1:
            slide_type = "hero"
        elif any(kw in title.lower() for kw in ["compare", "vs", "comparison"]):
            slide_type = "comparison"
        elif any(kw in title.lower() for kw in ["step", "how", "process", "guide"]):
            slide_type = "steps"
        elif any(kw in title.lower() for kw in ["faq", "question"]):
            slide_type = "faq"
        elif any(kw in title.lower() for kw in ["video", "watch"]):
            slide_type = "video"
        elif i == len(prs.slides):
            slide_type = "cta"

        slides.append({
            "number": i,
            "type": slide_type,
            "title": title,
            "items": [{"icon": "✅", "text": t} for t in texts],
            "narration": "",
            "narration_en": ""
        })

    # Also export slide images via LibreOffice
    os.system(f'libreoffice --headless --convert-to png --outdir "{output_dir}/images/slides/" "{pptx_path}" 2>/dev/null')

    out_path = os.path.join(output_dir, "slides.json")
    with open(out_path, "w") as f:
        json.dump({"slides": slides}, f, indent=2, ensure_ascii=False)

    print(f"✓ Extracted {len(slides)} slides → {out_path}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: extract_pptx.py <input.pptx> <output_dir>")
        sys.exit(1)
    extract(sys.argv[1], sys.argv[2])
