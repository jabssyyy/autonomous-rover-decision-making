# Autonomous Rover Decision-Making System

> **IETE Inception '26 — Problem Statement 04.1: Visual Identification & Decision Making**  
> An autonomous Mars rover system that identifies surface targets and decides onboard whether an unexpected scientific discovery is worth leaving its assigned mission for — closing the loop with zero real-time human intervention.

---

## Overview

Due to the **3 to 22-minute one-way radio communication delay** between Earth and Mars, real-time remote driving is impossible. While existing systems (such as NASA's AEGIS and recent research like ARTPS) either focus on narrow pre-programmed targets or rank discoveries for a human operator sitting at a desk, our system **closes the loop**:
* **The Mission:** Primary duty to navigate to and confirm assigned artificial mission markers (ArUco tags).
* **Opportunistic Discovery:** Uses visual perception and mathematical feature embedding to spot anomalous Martian rocks.
* **The Decision Engine:** A slack-driven adaptive policy that calculates remaining battery Watt-hours, guaranteeing mission completion with a 15% reserve gate before ever approving a detour for opportunistic science.
* **Delayed Ground Control:** Telemetry and audit logs stream to an Earth Mission Control dashboard with an authentic signal delay, proving that the rover acts autonomously before human commands could arrive.

---

## Repository Structure

```
├── brain/                   # Onboard autonomy engine (Python)
│   ├── main.py              # Main loop, WebSocket servers, 1 Hz decision cadence
│   ├── perception.py        # ArUco fiducials + YOLO26n / classical rock detection
│   ├── novelty.py           # Feature embedding & NoveltyMemory (cosine distance)
│   ├── policy.py            # Battery slack-driven utility arbitration & reserve gate
│   ├── contract.py          # Strict runtime message validation & anti-cheat guard
│   └── launch_judges.py     # All-in-one automated demo launcher
├── sim/                     # 3D Martian simulation environment (Godot 4.7)
├── panel/                   # Earth Mission Control Scientist Dashboard (Web UI)
├── docs/                    # Complete architectural & technical documentation
│   ├── context-iete.md      # Problem statement & deep research background
│   ├── novelty.md           # Core innovation, gap analysis & utility equations
│   ├── interface-contract.md# Network protocols, schemas & wire formats
│   ├── plan.md              # Master engineering & build plan
│   ├── progress.md          # Implementation checkpoints & verification log
│   ├── brain.md             # Detailed Brain specification
│   ├── sim.md               # Godot simulation environment specification
│   ├── panel.md             # Ground station dashboard specification
│   ├── rock-training.md     # Offline dataset preparation & YOLO fine-tuning
│   ├── judges-demo.md       # Live judge presentation guide
│   └── phase4-demo.md       # Stay vs. Deviate validation results
└── recordings/              # End-to-end mission demonstration recordings
```

---

## Documentation Index

All project documentation is organized in the [`docs/`](docs/) directory:

| Document | Description |
| :--- | :--- |
| [**Project Context & Research**](docs/context-iete.md) | Problem statement analysis, space flight heritage, and prior art comparison. |
| [**Novelty & Mathematical Formulation**](docs/novelty.md) | The closed-loop act-or-stay policy, utility equations, and habituation model. |
| [**Interface Contract**](docs/interface-contract.md) | Schemas for observations, actions, delayed telemetry, and ground uplinks. |
| [**Master Build Plan**](docs/plan.md) | Phased roadmap, environment setup, and engineering checkpoints. |
| [**Implementation Progress**](docs/progress.md) | Milestone acceptance logs and verification evidence. |
| [**Brain Specification**](docs/brain.md) | Perception pipeline, detector fallbacks, and threading model. |
| [**Simulation Specification**](docs/sim.md) | Godot Mars environment, physics rates, lighting, and camera optics. |
| [**Mission Control Dashboard**](docs/panel.md) | Web UI design, signal timeline, telemetry charts, and uplink console. |
| [**YOLO Training & Dataset**](docs/rock-training.md) | Synthetic dataset auto-labeling and training pipeline for YOLO26n. |
| [**Demonstration Guide**](docs/judges-demo.md) | Live presentation procedure, script, and Q&A reference. |
| [**Phase 4 Demonstrations**](docs/phase4-demo.md) | Verified stay-on-task vs. deviate run configurations and video logs. |

---

## Quickstart & Running the Demo

### 1. Requirements
* Python 3.10+ (with PyTorch, OpenCV, and WebSockets installed in `.venv`)
* Godot Engine 4.7.2-stable standard build

### 2. One-Click Launch
To start the Brain, launch the 3D Martian simulation, and open the Mission Control dashboard in your browser:
```powershell
.\.venv\Scripts\python.exe brain/launch_judges.py
```
This automatically boots:
1. **BRAIN Server** on port `8765` (sim) and `8766` (panel).
2. **Godot 3D Simulation** rendering the rover and terrain.
3. **Mission Control UI** at `http://127.0.0.1:8000/?tc=1&delay=3` with simulated signal delay.

---

## Author & Contributor

* **Jabin** ([@jabssyyy](https://github.com/jabssyyy)) — Lead Developer (Autonomy Brain, Computer Vision, Decision Policy, Integration)
