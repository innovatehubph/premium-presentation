# Slides JSON Schema

```json
{
  "brand": {
    "name": "ProductName",
    "subtitle": "Tagline",
    "logo": "images/logo.jpg",
    "colors": {
      "primary": "#a855f7",
      "secondary": "#ec4899",
      "accent": "#3b82f6",
      "success": "#22c55e"
    },
    "font": "Plus Jakarta Sans"
  },
  "slides": [
    {
      "number": 1,
      "type": "hero",
      "title": "Product Name",
      "subtitle": "Catchy tagline here",
      "badge": "🛡️ Category",
      "narration": "Narration script for this slide...",
      "narration_en": "Optional English version..."
    },
    {
      "number": 2,
      "type": "content",
      "title": "Slide Title",
      "badge": "🔑 Section Badge",
      "items": [
        {"icon": "✅", "text": "First bullet point"},
        {"icon": "✅", "text": "Second bullet point"}
      ],
      "narration": "Narration script..."
    },
    {
      "number": 3,
      "type": "comparison",
      "title": "Compare Products",
      "cards": [
        {
          "name": "Product A",
          "badge": "💜 Popular",
          "price": "₱450",
          "items": ["Feature 1", "Feature 2"],
          "highlight": true
        },
        {
          "name": "Product B",
          "price": "₱150",
          "items": ["Feature 1", "Feature 2"]
        }
      ],
      "narration": "Narration script..."
    },
    {
      "number": 4,
      "type": "steps",
      "title": "How It Works",
      "steps": [
        {"number": 1, "icon": "📱", "text": "Step one description"},
        {"number": 2, "icon": "📧", "text": "Step two description"}
      ],
      "narration": "Narration script..."
    },
    {
      "number": 5,
      "type": "video",
      "title": "Watch the Video",
      "video_src": "promo.mp4",
      "subtitle": "Description of video content"
    }
  ]
}
```

## Field Requirements

| Field | Required | Notes |
|-------|----------|-------|
| `number` | Yes | Sequential, 1-indexed |
| `type` | Yes | One of: hero, content, comparison, steps, features, faq, summary, cta, video |
| `title` | Yes | Main heading |
| `narration` | Yes | Voiceover script (except video type) |
| `badge` | No | Emoji + label shown as colored pill |
| `items` | For content/features/faq | Array of {icon, text} objects |
| `cards` | For comparison/summary | Array of card objects |
| `steps` | For steps type | Array of {number, icon, text} |
| `video_src` | For video type | Path to MP4 file |

## Audio Duration Mapping

After generating voiceovers, add `audio_duration` field to each slide:
```json
{ "number": 1, "audio_duration": 10.6, ... }
```
Used to calculate `data-t` animation timestamps.
