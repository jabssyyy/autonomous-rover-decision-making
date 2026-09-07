# Four-marker judge demo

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
