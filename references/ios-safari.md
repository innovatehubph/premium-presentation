# iOS Safari Compatibility Checklist

Every presentation MUST pass these checks before deployment.

## CSS

- [ ] `-webkit-backdrop-filter` prefix on ALL `backdrop-filter` properties
- [ ] `-webkit-background-clip: text` before `background-clip: text`
- [ ] No `inset` shorthand on inline styles (use `top:0;left:0;right:0;bottom:0`)
- [ ] `playsinline` attribute on ALL `<video>` elements
- [ ] No `OffscreenCanvas` usage

## Three.js / WebGL

- [ ] WebGL support check before creating renderer:
  ```javascript
  let gl;
  try { gl = canvas.getContext('webgl2') || canvas.getContext('webgl') } catch(e) {}
  if (!gl) { canvas.style.display = 'none'; return; }
  ```
- [ ] `powerPreference: 'low-power'` on mobile
- [ ] Antialiasing OFF on mobile
- [ ] Pixel ratio capped at 1.5 on mobile
- [ ] Particle count reduced to 200 on mobile
- [ ] Connection lines reduced to 150 max on mobile
- [ ] Light rays skipped entirely on mobile
- [ ] Canvas dimensions: use `top:0;left:0;width:100%;height:100%` not `inset:0`

## Images

- [ ] Lazy-load backgrounds (only current + adjacent slides)
  - Loading 20+ images (30MB) at once crashes iOS Safari
  - Use `data-bg` attribute, load via JS on slide change
- [ ] Optimize images: JPEG 80% quality, max 1920px width

## Audio

- [ ] Audio autoplay requires user interaction first (click "Start" button)
- [ ] `bgmusic.play()` inside user-triggered function
- [ ] Catch and handle play() promise rejection

## Video

- [ ] H.264 codec + AAC audio (MP4 container)
- [ ] `playsinline` attribute (prevents fullscreen hijack)
- [ ] Video slides bypass animation system (show elements immediately)
- [ ] Catch play() promise rejection
