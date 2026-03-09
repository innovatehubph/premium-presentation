# Slide Type HTML Patterns

## Hero (type: hero)
```html
<div class="slide active" data-s="1">
  <div class="slide-bg" data-bg="images/slides/bg_01.jpg"></div>
  <div class="si" style="gap:24px">
    <img src="images/logo.jpg" data-t="0.5" class="anim-scale" style="width:180px;height:180px;object-fit:contain;border-radius:18px" alt="Logo">
    <div data-t="1.2" class="anim badge pk">🛡️ Badge Text</div>
    <h1 data-t="2.0" class="ht anim">Product <span class="ac">Name</span></h1>
    <p data-t="3.5" class="sub anim" style="max-width:600px">Subtitle tagline here</p>
  </div>
</div>
```

## Content (type: content)
```html
<div class="slide" data-s="2">
  <div class="slide-bg" data-bg="images/slides/bg_02.jpg"></div>
  <div class="si">
    <div data-t="0.5" class="anim badge bl">🔑 Badge</div>
    <h2 data-t="1.5" class="st anim">Slide Title</h2>
    <div class="dv" data-t="2.5"></div>
    <div style="display:flex;flex-direction:column;gap:10px;width:100%;max-width:800px">
      <div data-t="3.5" class="bi anim">✅ <span>First bullet point</span></div>
      <div data-t="5.0" class="bi anim">✅ <span>Second bullet point</span></div>
      <div data-t="6.5" class="bi anim">✅ <span>Third bullet point</span></div>
    </div>
  </div>
</div>
```

## Comparison (type: comparison)
```html
<div class="slide" data-s="3">
  <div class="slide-bg" data-bg="images/slides/bg_03.jpg"></div>
  <div class="si">
    <div data-t="0.5" class="anim badge pp">📊 Badge</div>
    <h2 data-t="1.5" class="st anim">Comparison Title</h2>
    <div class="cr" style="display:flex;gap:24px;flex-wrap:wrap;justify-content:center;width:100%;max-width:900px">
      <div data-t="3.0" class="cd anim-scale">
        <div class="badge pk" style="margin-bottom:12px">💜 Card Badge</div>
        <h3 class="cn">Product A</h3>
        <div class="pr">₱450</div>
        <div style="display:flex;flex-direction:column;gap:8px">
          <div class="bi">✅ <span>Feature 1</span></div>
          <div class="bi">✅ <span>Feature 2</span></div>
        </div>
      </div>
      <div data-t="6.0" class="cd anim-scale">
        <h3 class="cn">Product B</h3>
        <div class="pr">₱150</div>
        <div style="display:flex;flex-direction:column;gap:8px">
          <div class="bi">✅ <span>Feature 1</span></div>
        </div>
      </div>
    </div>
  </div>
</div>
```

## Steps (type: steps)
```html
<div class="slide" data-s="4">
  <div class="slide-bg" data-bg="images/slides/bg_04.jpg"></div>
  <div class="si">
    <div data-t="0.5" class="anim badge bl">📱 Badge</div>
    <h2 data-t="1.5" class="st anim">How It Works</h2>
    <div style="display:flex;flex-direction:column;gap:12px;width:100%;max-width:700px">
      <div data-t="3.0" class="stp anim-left">
        <span class="sn">1</span>
        <span>📱 Step one description</span>
      </div>
      <div data-t="5.0" class="stp anim-left">
        <span class="sn">2</span>
        <span>📧 Step two description</span>
      </div>
    </div>
  </div>
</div>
```

## Video (type: video)
```html
<div class="slide" data-s="23">
  <div class="slide-bg" data-bg="images/slides/bg_23.jpg"></div>
  <div class="si" style="gap:16px;max-width:100%">
    <div class="anim badge pk">🎬 Video</div>
    <h2 class="st anim">Video Title</h2>
    <div class="anim-scale" style="width:100%;max-width:960px">
      <video id="slide-video" style="width:100%;border-radius:20px;border:2px solid rgba(168,85,247,0.2)" controls preload="auto" playsinline>
        <source src="video.mp4" type="video/mp4">
      </video>
    </div>
  </div>
</div>
```
**Important**: Video slides must bypass the audio-sync animation system. In `setupSlideElements()`, detect video slides and show all elements immediately.

## CTA / Closing (type: cta)
```html
<div class="slide" data-s="N">
  <div class="slide-bg" data-bg="images/slides/bg_N.jpg"></div>
  <div class="si" style="gap:20px">
    <img src="images/logo.jpg" data-t="0.5" class="anim-scale" style="width:140px;border-radius:16px" alt="Logo">
    <h1 data-t="2.0" class="ht anim" style="font-size:clamp(1.8rem,4vw,3rem)">Call to <span class="ac">Action</span></h1>
    <p data-t="4.0" class="sub anim" style="max-width:500px">Closing message here</p>
  </div>
</div>
```

## CSS Classes Reference

| Class | Purpose |
|-------|---------|
| `anim` | Fade up from bottom |
| `anim-scale` | Scale + fade in |
| `anim-left` | Slide in from left |
| `anim-right` | Slide in from right |
| `bi` | Bullet item (flex row, hover glow) |
| `cd` | Card (glassmorphism, gradient border) |
| `stp` | Step item (numbered, left accent) |
| `dv` | Divider line |
| `badge` | Colored pill label |
| `pk` | Pink badge variant |
| `bl` | Blue badge variant |
| `pp` | Purple badge variant |
| `gn` | Green badge variant |
| `st` | Slide title (h2) |
| `ht` | Hero title (h1) |
| `ac` | Accent text (gradient color) |
| `pr` | Price text (large, gradient) |
| `cn` | Card name |
| `sn` | Step number circle |
| `si` | Slide inner (z-index above bg) |
| `ref-img` | Clickable reference image |
