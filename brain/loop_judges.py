"""Repeat complete four-marker presentation episodes; each episode is recorded separately."""
import json
import subprocess
import time
from launch_judges import main, SIM


def completed(path):
    if not path.exists():
        return False
    lines = path.read_text(encoding='utf-8').splitlines()
    for line in reversed(lines):
        try:
            mission = json.loads(line)['mission']
        except json.JSONDecodeError:
            continue  # writer may currently be appending its last line
        return mission['assigned_markers'] == ['M01', 'M02', 'M03', 'M04'] and set(mission['confirmed_markers']) == set(mission['assigned_markers'])
    return False


def stop(process):
    if process.poll() is None:
        process.terminate()
        try:
            process.wait(timeout=8)
        except subprocess.TimeoutExpired:
            process.kill()


def run():
    cycle = 0
    http = None
    while True:
        out, brain, godot, server = main(open_browser=cycle == 0, start_http=cycle == 0)
        http = server or http
        cycle += 1
        print('MISSION CYCLE', cycle, flush=True)
        recording = SIM.parent / 'runs' / out.name / 'observations.jsonl'
        while not completed(recording):
            if brain.poll() is not None or godot.poll() is not None:
                stop(brain); stop(godot)
                print('Demo stopped by user or process exit; loop ended.', flush=True)
                return
            time.sleep(.5)
        print('All four confirmed. Fresh mission in 5 seconds.', flush=True)
        time.sleep(5)  # allow final confirmation through the 3-second downlink
        stop(godot)
        stop(brain)


if __name__ == '__main__':
    run()
