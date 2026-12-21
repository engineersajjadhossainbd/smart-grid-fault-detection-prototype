"""CLI: train fault classifier on simulated waveforms, evaluate, plot.
Usage: python -m smart_grid.cli --out results/
"""
from __future__ import annotations
import argparse, json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from .signals import make_dataset, simulate_waveform, FAULT_TYPES, FS

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--n-per-class", type=int, default=300)
    ap.add_argument("--out", default="results"); ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args(argv)
    X, y = make_dataset(args.n_per_class, args.seed)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=args.seed, stratify=y)
    clf = RandomForestClassifier(n_estimators=300, random_state=args.seed, n_jobs=-1)
    clf.fit(Xtr, ytr); pred = clf.predict(Xte)
    acc = float(accuracy_score(yte, pred))
    os.makedirs(args.out, exist_ok=True)
    report = classification_report(yte, pred, output_dict=True, zero_division=0)
    metrics = {"accuracy": round(acc, 4),
               "per_class_f1": {k: round(report[k]["f1-score"], 4) for k in FAULT_TYPES},
               "n_train": int(len(ytr)), "n_test": int(len(yte))}
    json.dump(metrics, open(os.path.join(args.out, "metrics.json"), "w"), indent=2)
    rng = np.random.default_rng(7)
    fig, axes = plt.subplots(2, 3, figsize=(11, 5), sharex=True, sharey=True)
    t = np.arange(int(FS * 0.2)) / FS * 1000
    for ax, kind in zip(axes.flat, FAULT_TYPES):
        ax.plot(t, simulate_waveform(kind, rng), lw=0.9)
        ax.set_title(kind); ax.set_xlabel("ms")
    axes[0, 0].set_ylabel("Voltage (pu)")
    fig.suptitle(f"Simulated grid waveforms by fault type (classifier accuracy {acc:.1%})")
    fig.tight_layout(); fig.savefig(os.path.join(args.out, "results.png"), dpi=150)
    print(json.dumps(metrics, indent=2)); return metrics

if __name__ == "__main__":
    main()
