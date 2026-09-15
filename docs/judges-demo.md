# Four-marker judge demo

Loop mode: run `.venv/Scripts/python.exe brain/loop_judges.py` after stopping an
older session. The judge profile now selects mission markers in M01-M04 order;
optional rock investigations remain policy decisions. Once all four confirmations
are recorded, the supervisor waits five seconds for PANEL, then starts a fresh
episode at M01 with initial pose, full demo energy and fresh BRAIN memory. This
is an explicit presentation reset, not physical recharging or a return journey.
PANEL reloads on the fresh episode clock. Close Godot to end the loop.
Each episode has its own recording. Order and completion-trigger checks passed;
the first live looping route still needs end-to-end observation.

Opt-in profiles: `brain/demo/judges.yaml` and `judges-brain.yaml`.
Four assigned markers M01-M04 run down a clear 40-metre corridor, with three
unusual roadside rocks. The default scene remains unchanged. BRAIN receives
camera/pose/budget inputs, never simulator object positions or identities.

This presentation uses trained YOLO and ResNet18, 1000 Wh, an eight-second
appearance warm-up, physical seconds and a **three-second** communication delay.
It is separate from the standard 60-second experiment.

After stopping a previous session, run `.venv/Scripts/python.exe brain/launch_judges.py`.
The launcher opens Godot and PANEL and saves logs/process IDs in `recordings/judges-*`.
PANEL: http://127.0.0.1:8000/?tc=1&delay=3 .

Godot import passed. Observe all four marker confirmations before claiming full
route success. Unusual asset placement does not guarantee novelty or scientific
value; inspection remains a real policy decision. The verified Phase 4 videos
remain the fallback. The new route has not yet completed an end-to-end check.
