import numpy as np
import sounddevice as sd
from scipy.signal import butter, lfilter
from scipy.io.wavfile import write 

# === Constants ===
DURATION = 120            # Total duration of the soundscape in seconds
SAMPLE_RATE = 44100       # Audio sample rate (standard for high-quality audio)
AMPLITUDE = 32767         # Max amplitude for 16-bit PCM audio
FADE_DURATION = 5         # Duration for fade-in and fade-out (in seconds)
BASE_FREQ = 80            # Base frequency for Earth's hum (Hz), adjusted for human hearing
SCHUMANN_BASE = 7.83      # Fundamental Schumann Resonance frequency (Hz)
SHIFT_FACTOR = 4          # Factor to shift low-frequency Schumann waves into audible range

# === Time Array ===
t = np.linspace(0, DURATION, int(SAMPLE_RATE * DURATION), endpoint=False)

# === Fade Envelope ===
# Create smooth fade-in and fade-out envelopes to avoid harsh starts/ends
fade_samples = int(SAMPLE_RATE * FADE_DURATION)
fade_in = np.linspace(0, 1, fade_samples)
fade_out = np.linspace(1, 0, fade_samples)
sustain = np.ones(len(t) - 2 * fade_samples)
envelope = np.concatenate((fade_in, sustain, fade_out))

# === Earth Hum Wave ===
# A steady sine wave mimicking Earth's deep hum
earth_hum = 0.06 * np.sin(2 * np.pi * BASE_FREQ * t)

# === Breathing Modulation ===
# Simulates a slow natural breathing rhythm by gently modulating the base frequency
mod_rate = 0.015            # Very slow modulation rate (Hz)
mod_depth = 4               # Depth of pitch fluctuation
breath_wave = 0.03 * np.sin(
    2 * np.pi * (BASE_FREQ + mod_depth * np.sin(2 * np.pi * mod_rate * t)) * t
)

# === Ocean Noise Generator ===
# Function to apply a low-pass filter to white noise to simulate ocean waves
def lowpass(data, cutoff=500, fs=44100, order=6):
    nyq = 0.5 * fs
    norm_cutoff = cutoff / nyq
    b, a = butter(order, norm_cutoff, btype='low')
    return lfilter(b, a, data)

# Generate soft filtered ocean noise with a slow swelling envelope
raw_noise = np.random.normal(0, 1, len(t))
soft_noise = lowpass(raw_noise, cutoff=500)
wave_env = 0.6 * (1 + np.sin(2 * np.pi * 0.02 * t))  # Very slow wave-like pulsing
ocean_wave = 0.04 * soft_noise * wave_env

# === Schumann Resonance Harmonics ===
# Add a few harmonics of Schumann resonance shifted up to audible range
schumann_wave = np.zeros_like(t)
for h in [1, 2, 3]:
    freq = h * SCHUMANN_BASE * SHIFT_FACTOR
    schumann_wave += (0.015 / h) * np.sin(2 * np.pi * freq * t)

# === Stereo Mixing ===
# Left and right channels are slightly different to give spatial depth
left = (earth_hum + breath_wave + 0.8 * ocean_wave + 0.3 * schumann_wave) * envelope
right = (earth_hum + breath_wave + 0.3 * ocean_wave + 0.8 * schumann_wave) * envelope
stereo = np.column_stack((left, right))  # Combine into 2-channel (stereo) output


# === Export to WAV ===
filename = "earth_soundscape.wav"
stereo_int16 = np.int16(stereo * AMPLITUDE)
write(filename, SAMPLE_RATE, stereo_int16)
print(f"✅ Exported soundscape to '{filename}'")

# === Playback with Graceful Exit ===
try:
    sd.play(stereo, SAMPLE_RATE)
    sd.wait()  # Wait until playback finishes
except KeyboardInterrupt:
    sd.stop()
    print("\nPlayback stopped manually.")
