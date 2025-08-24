# Black Hole Simulation Handbook

*A visual + mathematical + code-focused companion to the main documentation.*

---

## 1. Visual Overview

### Black Hole Anatomy

* **Singularity** → the infinitely dense core (not directly rendered, replaced by an opaque region).
* **Event Horizon** → radius `r_s = 2GM/c²`. Beyond this, no light escapes.
* **Photon Sphere** → unstable orbit at `1.5 r_s` (Schwarzschild). Appears as a bright ring.
* **Accretion Disk** → superheated plasma orbiting near ISCO.
* **Corona** → hot, diffuse plasma around the black hole, emitting X-ray/soft light.
* **Relativistic Effects** → lensing, Doppler boosting, gravitational redshift.

---

## 2. Core Math

### Schwarzschild Radius

```math
r_s = \frac{2GM}{c^2}
```

Where:

* G = gravitational constant
* M = black hole mass
* c = speed of light

### ISCO (Innermost Stable Circular Orbit)

* Non-rotating (Schwarzschild): `r_ISCO = 3r_s`
* Rotating (Kerr, spin `a`):

```math
r_{ISCO} = r_s \left( 3 + Z_2 - \sqrt{(3 - Z_1)(3 + Z_1 + 2Z_2)} \right)
```

Where:

* `Z_1 = 1 + (1-a^2)^{1/3} [ (1+a)^{1/3} + (1-a)^{1/3} ]`
* `Z_2 = \sqrt{3a^2 + Z_1^2}`

### Light Bending (weak-field approx)

```math
\alpha = \frac{4GM}{c^2 b} = \frac{2r_s}{b}
```

Where:

* `b` = impact parameter
* `α` = deflection angle

### Doppler Boosting

Observed intensity:

```math
I_{obs} = I_0 (1 - \beta \cos \theta)^{-3}
```

Where:

* `β = v/c`
* `θ` = angle between velocity and line of sight

---

## 3. Shader Pipeline Walkthrough

### a) Ray Initialization

We shoot a ray from the camera into scene space:

```glsl
vec3 fw = ...; // forward
vec3 rt = ...; // right
vec3 up = ...; // up
vec2 uv = (fragCoord / res - 0.5) * fov;
vec3 rd = normalize(fw + uv.x * rt + uv.y * up);
```

### b) Ray Marching

We iterate through space, updating ray direction with pseudo-geodesic correction:

```glsl
for(int i=0; i<steps; i++){
    float r = length(p);
    if(r < rs) break; // captured

    // shading (disk + corona)
    col += shadeStep(p, rd, ...);

    // gravity bending
    vec3 rhat = p / r;
    rd += (-k * rhat / (r*r + eps)) * dt;

    // spin-induced swirl
    rd += swirl * cross(diskNormal, rd) * dt;
    rd = normalize(rd);

    // step forward
    p += rd * stepSize;
}
```

### c) Disk Shading (emission + Doppler)

```glsl
vec3 diskEmission(vec3 p, vec3 rd){
    float r = length(p);
    float heat = clamp((rOuter - r) / (rOuter - rInner), 0.0, 1.0);
    vec3 base = mix(vec3(0.95,0.62,0.28), vec3(1.0,0.86,0.65), heat);

    float beta = ...; float view = dot(tangent, -rd);
    float doppler = pow(1.0 - beta * view, -3.0);

    return base * heat * doppler;
}
```

### d) Corona Shading (Gaussian shell)

```glsl
float corona = u_core * exp(-0.5 * pow((r - 1.5*rs)/sigma, 2.0));
vec3 cCol = mix(vec3(1.0,0.9,0.75), vec3(1.0,0.8,0.6), ...);
col += corona * cCol;
```

### e) Absorption (Beer-Lambert law)

```glsl
col += emis * dt * T;
T *= exp(-u_absorb * density * dt);
```

### f) Post-Processing (Bloom + Tone Mapping)

* Bright-pass filter → extract highlights.
* Dual-pass Gaussian blur.
* Composite back with tone mapping:

```glsl
vec3 tonemap(vec3 c){
    return c / (1.0 + c);
}
```

---

## 4. Code Observations

* Adaptive step size stabilizes near horizon.
* Alpha channel encodes visibility (useful for toggling silhouettes).
* Bloom dramatically increases cinematic feel but must be balanced with absorption.
* Core glow & absorb provide tunable artistic–physical balance.

---

## 5. What Can Be Improved

* Proper Kerr metric geodesics instead of heuristic bending.
* More accurate ISCO radius linked to spin.
* Relativistic redshift (currently implicit, but not explicit).
* Polar jets rendering (optional feature).
* Temporal accumulation + denoising for path-traced look.

---

## 6. Next Steps

* Illustrate photon rings with multiple light orbits.
* Animate infalling matter streams (spiral turbulence).
* Add polar jets (relativistic beams along axis).
* GPU-based accumulation for crisper, high-res frames.
* Build a gallery of presets: *M87, Sgr A*, Thin disk, Thick disk, Chaos mode.\*

---

**This handbook is the deep-dive technical reference.** The main doc explains the *what* and *why*, this explains the *how* with math + code. Future contributors can extend the shading model or just tweak parameters for new looks.
