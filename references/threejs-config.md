# Three.js Background Configuration

## Default Parameters

```javascript
// Mobile detection
const isMobile = /iPhone|iPad|iPod|Android/i.test(navigator.userAgent);

// Renderer
powerPreference: isMobile ? 'low-power' : 'high-performance'
antialias: !isMobile
pixelRatio: Math.min(devicePixelRatio, isMobile ? 1.5 : 2)

// Particles
particleCount: isMobile ? 200 : 800
particleSize: 0.15
particleOpacity: 0.4
blending: THREE.AdditiveBlending

// Connection lines
maxLines: isMobile ? 150 : 600
connectionThreshold: 6  // distance units
lineOpacity: 0.06
checkCount: isMobile ? 40 : 100  // particles to check for connections

// Geometries (5 shapes)
geometryOpacity: 0.04
wireframe: true
shapes: [icosahedron(4), octahedron(3), torus(2.5,0.4), dodecahedron(2.5), tetrahedron(2)]

// Light rays (desktop only)
rayCount: 5
rayOpacity: 0.015

// Camera
cameraZ: 30
swayX: sin(time*0.3) * 1.5
swayY: cos(time*0.2) * 1.0
```

## Color Palette

Match to brand colors. Default:
```javascript
const palette = [
  new THREE.Color(0xa855f7),  // purple (primary)
  new THREE.Color(0xec4899),  // pink (secondary)
  new THREE.Color(0x3b82f6),  // blue (accent)
  new THREE.Color(0x22c55e),  // green (success)
];
```

## Pulse Effect on Slide Transition

```javascript
window.pulseParticles = function() {
  gsap.to(particleMaterial, {
    opacity: 0.7, duration: 0.3,
    onComplete: () => gsap.to(particleMaterial, {opacity: 0.4, duration: 1})
  });
  shapes.forEach(s => {
    gsap.to(s.mesh.material, {
      opacity: 0.08, duration: 0.3,
      onComplete: () => gsap.to(s.mesh.material, {opacity: 0.04, duration: 1})
    });
  });
};
```

## Performance Tuning

| Setting | Low-end | Mid | High-end |
|---------|---------|-----|----------|
| Particles | 100 | 400 | 800 |
| Lines | 50 | 300 | 600 |
| Geometries | 2 | 3 | 5 |
| Light rays | 0 | 3 | 5 |
| Pixel ratio | 1 | 1.5 | 2 |
| Antialias | off | off | on |
