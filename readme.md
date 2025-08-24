# 🌀 Black Hole Simulation Project — Documentation

---

## 1. Introduction

This project is an interactive **WebGL-based 3D simulation of a black hole** with an accretion disk, relativistic light bending, and cinematic post-processing (dual-pass Gaussian bloom). It is built using **HTML, CSS, and JavaScript with raw WebGL shaders**. The goal is to create a visually engaging and scientifically inspired demo that captures the essence of phenomena around astrophysical black holes.

This document serves as a **reference manual** for contributors and learners. It introduces the astrophysical background, explains the computer graphics and physics concepts used, walks through the code architecture, and lists current limitations and future plans.

---

## 2. Astrophysical Concepts

### 2.1 Black Hole Basics

* **Event Horizon**: The boundary beyond which nothing, not even light, can escape.
* **Singularity**: The central point of infinite density (not directly visible).
* **Photon Sphere**: A spherical region (at \~1.5× the Schwarzschild radius) where photons can orbit.
* **Accretion Disk**: A rotating disk of gas and dust heated by friction and tidal forces, emitting bright radiation.
* **Relativistic Beaming**: Light from material moving close to the speed of light is Doppler-boosted, making the approaching side brighter.

### 2.2 Visual Phenomena

* **Gravitational Lensing**: Bending of light paths near the black hole.
* **Relativistic Doppler Effect**: Asymmetry in brightness of the disk due to orbital velocity.
* **Photon Ring**: A sharp ring-like structure caused by strongly lensed light near the photon sphere.
* **Corona/Jet** (optional): High-energy plasma near the poles, not yet implemented but planned.

---

## 3. Graphics Concepts

### 3.1 Rendering Approach

We use **ray marching** in a fragment shader to simulate light rays traveling near a black hole:

* The camera casts rays into the scene.
* Rays are bent iteratively according to approximate geodesic equations.
* The accretion disk and corona are modeled as **volumetric emissive/absorbing media**.
* Starfield background provides contrast.

### 3.2 Post-Processing

* **Dual-Pass Gaussian Bloom**: Extracts bright parts of the image, applies horizontal and vertical blur, and recombines with the base scene.
* **Tone Mapping**: Reinhard operator to map HDR colors to LDR display.
* **Optional Vignette**: Subtle radial darkening for cinematic feel.

---

## 4. Code Architecture

### 4.1 File Structure

* **HTML**: Sets up canvas and UI panel.
* **CSS**: Provides minimal glassy UI styling.
* **JavaScript**: Main logic for WebGL, shaders, UI wiring, and animation loop.
* **GLSL Shaders**:

  * Scene Shader (`sceneFrag`): Handles ray marching and volumetric shading.
  * Bright Pass (`threshFrag`): Extracts highlights for bloom.
  * Blur Shader (`blurFrag`): Separable Gaussian blur.
  * Composite Shader (`compFrag`): Combines scene and bloom, applies tone mapping.

### 4.2 State & Controls

* **Camera**: Orbit controls (yaw, pitch, zoom).
* **Physical Parameters**: Mass, spin, disk tilt, disk radius/thickness.
* **Rendering Parameters**: Step count, step size, resolution scaling, exposure.
* **Bloom Controls**: Threshold, strength, radius.
* **Other Controls**: Hard silhouette toggle, randomizer, presets (M87, Sgr A\*, thin/thick disks).

### 4.3 Event Flow

1. **UI Input → State Update**
2. **Render Loop**:

   * Scene rendering to framebuffer.
   * Bright pass → blur passes.
   * Composite and tone map to screen.

---

## 5. Code Walkthrough

### 5.1 Scene Shader (Ray Marching)

* Initialize ray from camera.
* Iteratively step forward while bending direction by gravity (approximate Newtonian + frame dragging term for spin).
* Accumulate emission from disk and corona.
* Apply absorption using Beer-Lambert law.
* Stop if ray falls inside event horizon (mark as captured).

### 5.2 Disk & Corona Model

* **Disk**: Gaussian vertical density, radial inner/outer cutoff, Doppler boosting.
* **Corona**: Spherical Gaussian emission around photon sphere.

### 5.3 Bloom Pipeline

1. Extract highlights.
2. Blur horizontally, then vertically.
3. Additively blend with base scene.

### 5.4 UI Integration

Each slider updates a `state` object. Shaders read uniforms from this state every frame.

---

## 6. Observations & Learnings

* The **dual-pass bloom** makes the image cinematic but must be tuned (threshold & sigma).
* The **disk appearance** is sensitive to step count and step size (balance performance vs. quality).
* **Hard silhouette toggle** allows switching between realistic semi-transparent lensing and the movie-like “completely black core.”
* Adding absorption improved the realism of the disk, preventing over-glow.
* Corona gives a nice visual but requires tuning to avoid overwhelming the disk.

---

## 7. Limitations

* Ray bending uses an **approximate Newtonian + frame dragging model**, not full GR geodesics.
* No jets or magnetic field effects yet.
* Performance may drop on low-end GPUs due to ray marching step count.
* Disk structure is simplified — no turbulence, filaments, or infall yet.

---

## 8. Future Plans

* Add **spiral infall effect**: disk material being pulled inward dynamically.
* Implement **jets**: twin beams along spin axis.
* Add **ISCO (Innermost Stable Circular Orbit)** slider tied to spin.
* Enhance **starfield** with parallax.
* Explore **full Kerr metric** ray tracing for scientific accuracy.
* Add **VR support** for immersive exploration.

---

## 9. Conclusion

This project blends **astrophysics, graphics programming, and shader art** to create a black hole simulator that is visually stunning and educational. It is not a scientific simulation but a **physically inspired visualization** meant for learning, experimentation, and artistic exploration.

Anyone contributing can use this document to:

* Understand the astrophysical basis.
* Grasp the rendering pipeline.
* Extend the project with new features (jets, spirals, turbulence, GR accuracy).

---

 *Next milestone*: Add **spiraling infall disk arms** with turbulence modulation, while keeping a clean reference snapshot intact.
