import numpy as np
from smart_grid.signals import simulate_waveform, extract_features, make_dataset, FAULT_TYPES

def test_waveform_length_and_types():
    rng = np.random.default_rng(0)
    for kind in FAULT_TYPES:
        v = simulate_waveform(kind, rng)
        assert len(v) == 1000 and np.all(np.isfinite(v))

def test_sag_reduces_rms():
    rng = np.random.default_rng(1)
    normal = np.sqrt(np.mean(simulate_waveform("normal", rng) ** 2))
    sag = np.sqrt(np.mean(simulate_waveform("voltage_sag", rng) ** 2))
    assert sag < normal

def test_feature_vector_and_dataset():
    X, y = make_dataset(n_per_class=10, seed=3)
    assert X.shape == (60, 10) and set(y) == set(FAULT_TYPES)
    assert len(extract_features(simulate_waveform("harmonics", np.random.default_rng(0)))) == 10
