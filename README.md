# ⚡ Smart Grid Protection and Fault-Detection Prototype

**A prototype for smart grid protection with real-time fault detection and anomaly analysis (2018–2020).**

[![Status](https://img.shields.io/badge/Status-Prototype_(2018–2020)-6C757D?style=flat-square)](https://sajjad-shawon.vercel.app)
[![Author](https://img.shields.io/badge/Author-Sajjad_Hossain_Shawon-0B2C4A?style=flat-square)](https://github.com/engineersajjadhossainbd)

> ⚠️ **Repository status:** This is a showcase summary of an undergraduate-era prototype project. It documents the concept and scope honestly; original hardware artifacts are not published here; the detection logic is reproduced as tested simulation code below.

## 📌 Overview

Developed during my B.Sc. in Electrical & Electronic Engineering at **BRAC University**, this project prototyped **smart grid protection with real-time fault detection and anomaly analysis** — sensing abnormal grid conditions and flagging them for protective action, rather than relying only on conventional fixed-threshold protection.

## 🎯 Problem

Conventional grid protection reacts after faults occur. As grids integrate more distributed renewable generation, operators need **faster, smarter detection** — sensing, analyzing, and responding to anomalies in real time to protect equipment and maintain reliability.

## 🔬 Approach

- Prototype-level design for **smart grid protection**
- **Real-time fault detection** with anomaly analysis of monitored signals
- Embedded sensing/control concepts applied to power-system protection

## 🛠️ Tools & Skills

Smart Grid · Fault Detection · IoT · Embedded Systems · Sensors & Automation

Related coursework-era projects: Remote Controlled Robo-Soccer Car (Arduino & Bluetooth, 2019 — Outstanding Project Showcasing Award, BRAC University), Automated Water Level Indicator, Temperature Control System.

## 📍 Status

- ✅ Prototype developed (2018–2020)
- 🔭 The fault-detection theme continues in my current research: [AI-Based Fault Detection for Wind-Turbine Systems](https://github.com/engineersajjadhossainbd/ai-fault-detection-wind-turbine)

## 🔗 Links

- 🌐 Portfolio: [sajjad-shawon.vercel.app](https://sajjad-shawon.vercel.app)
- 🆔 ORCID: [0009-0009-0497-5335](https://orcid.org/0009-0009-0497-5335)
- ✉️ Contact: [engineer.sajjad.hossain.bd@gmail.com](mailto:engineer.sajjad.hossain.bd@gmail.com)

---

## 💻 Code in this repository

Runnable simulation + classifier reproducing the prototype's fault-detection logic:

- `src/smart_grid/signals.py` — 50 Hz waveform simulator (normal, sag, swell, harmonics, transient, interruption) with amplitude/frequency variation and noise; protection features (cycle RMS profile, crest factor, THD proxy, HF energy)
- `src/smart_grid/cli.py` — RandomForest training/evaluation, metrics + waveform plot

```bash
pip install -r requirements.txt
python examples/run_demo.py
python -m pytest tests/ -q
```

### Example results (simulated waveforms, 1,800 records)

![Results](results/results.png)

Test accuracy **1.000** with per-class F1 = 1.000 on the simulated dataset (`results/metrics.json`). Simulated classes are cleanly separable by design; this validates the feature/classifier pipeline, not field performance.

MIT licensed — see [LICENSE](LICENSE).
