"""Grid voltage waveform simulator with labelled power-quality fault types.

Simulated 50 Hz waveforms (normal, sag, swell, harmonics, transient,
interruption) for protection/fault-detection method development.
All data are SIMULATED.
"""
from __future__ import annotations
import numpy as np

FAULT_TYPES = ("normal", "voltage_sag", "voltage_swell", "harmonics",
               "transient", "interruption")
FS = 5000          # sampling frequency (Hz)
F0 = 50.0          # grid frequency (Hz)
DURATION = 0.2     # seconds per record (10 cycles)

def simulate_waveform(kind: str, rng: np.random.Generator) -> np.ndarray:
    t = np.arange(int(FS * DURATION)) / FS
    phase = rng.uniform(0, 2 * np.pi)
    amp = rng.uniform(0.92, 1.08); freq = F0 + rng.uniform(-0.4, 0.4)
    v = amp * np.sin(2 * np.pi * freq * t + phase)
    start = int(rng.uniform(0.25, 0.55) * len(t)); end = int(rng.uniform(0.75, 0.95) * len(t))
    if kind == "voltage_sag":
        v[start:end] *= rng.uniform(0.45, 0.85)
    elif kind == "voltage_swell":
        v[start:end] *= rng.uniform(1.12, 1.45)
    elif kind == "harmonics":
        v = v + rng.uniform(0.07, 0.22) * np.sin(2 * np.pi * 3 * freq * t + phase) \
              + rng.uniform(0.04, 0.14) * np.sin(2 * np.pi * 5 * freq * t)
    elif kind == "transient":
        c = int(rng.uniform(0.35, 0.65) * len(t))
        v = v + rng.uniform(0.45, 1.2) * np.exp(-np.abs(np.arange(len(t)) - c) / rng.uniform(8, 25)) \
              * np.sin(2 * np.pi * rng.uniform(600, 1200) * t)
    elif kind == "interruption":
        v[start:end] *= rng.uniform(0.0, 0.08)
    elif kind != "normal":
        raise ValueError(f"unknown fault type: {kind}")
    return v + rng.normal(0, 0.05, len(t))

def extract_features(v: np.ndarray) -> np.ndarray:
    """Protection-relevant features: RMS profile, peaks, THD proxy, crest factor."""
    cycles = v.reshape(10, -1)
    cycle_rms = np.sqrt(np.mean(cycles ** 2, axis=1))
    spectrum = np.abs(np.fft.rfft(v * np.hanning(len(v))))
    freqs = np.fft.rfftfreq(len(v), 1 / FS)
    def band(f): return spectrum[np.argmin(np.abs(freqs - f))]
    fund = band(F0) + 1e-9
    thd = np.sqrt(band(150) ** 2 + band(250) ** 2 + band(350) ** 2) / fund
    hf = spectrum[freqs > 500].sum() / (spectrum.sum() + 1e-9)
    return np.array([
        cycle_rms.min(), cycle_rms.max(), cycle_rms.mean(), cycle_rms.std(),
        np.max(np.abs(v)), np.sqrt(np.mean(v ** 2)),
        np.max(np.abs(v)) / (np.sqrt(np.mean(v ** 2)) + 1e-9),  # crest factor
        thd, hf, np.mean(np.abs(np.diff(v))),
    ])

FEATURE_NAMES = ["rms_min", "rms_max", "rms_mean", "rms_std", "peak", "rms",
                 "crest_factor", "thd_proxy", "hf_energy_ratio", "mean_abs_diff"]

def make_dataset(n_per_class: int = 300, seed: int = 42):
    rng = np.random.default_rng(seed)
    X, y = [], []
    for kind in FAULT_TYPES:
        for _ in range(n_per_class):
            X.append(extract_features(simulate_waveform(kind, rng))); y.append(kind)
    return np.array(X), np.array(y)
