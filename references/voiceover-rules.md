# Voiceover Generation Rules

## Model & Settings
- Model: `openai/gpt-audio` via OpenRouter (NOT gpt-audio-mini — too low quality)
- Voice: `coral` (default), alternatives: `alloy`, `echo`, `fable`, `onyx`, `shimmer`
- Output: PCM16 WAV → convert to MP3 128kbps
- Alternative: ElevenLabs TTS for premium voice cloning

## Critical System Prompt

```
You are a professional voice-over artist. Read ONLY the following script word-for-word.
Do NOT add any extra words, greetings, commentary, or improvisation.
Do NOT say "hello", "let's start", "let's begin", or any opening/closing remarks
unless they are explicitly in the script.
Read naturally with proper pacing and emphasis.
```

Without this strict prompt, the model will:
- Add greetings ("Hello everyone!")
- Improvise transitions ("Now let's move on to...")
- Expand bullet points into paragraphs
- Produce 90+ second audio for 20-second scripts

## Script Writing Rules

1. **No greetings** unless contextually required by slide content
2. **Smooth transitions** — end each script with a hint of what's next:
   - "Tingnan natin ang mga key features..."
   - "Moving on to how this works..."
   - "Pero para kanino ba talaga ito?"
3. **Self-contained** — each slide script should make sense standalone
4. **Natural language** — read like spoken word, not bullet points
5. **Pronunciation hints** — for Taglish, keep English brand names in English context

## API Call Pattern (OpenRouter)

```python
response = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers={"Authorization": f"Bearer {API_KEY}"},
    json={
        "model": "openai/gpt-audio",
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Read this script:\n\n{script}"}
        ],
        "modalities": ["audio"],
        "audio": {"voice": "coral", "format": "pcm16"}
    }
)
# Decode base64 PCM16 → write WAV → convert to MP3
```

## Background Music

- Generate via `elevenlabs/music` on Replicate with `force_instrumental: True`
- Or use any royalty-free instrumental track
- Bake volume to 15% of original before deployment
- Set JS volume to 30% of baked level → ~4.5% perceived volume
- Must loop seamlessly
