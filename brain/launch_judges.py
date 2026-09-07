"""Start the four-marker judge profile after stopping the previous session."""
from pathlib import Path
import json, subprocess, sys, time, webbrowser
ROOT=Path(__file__).resolve().parent.parent
SIM=Path('C:/dev/iete-integration/sim')
GODOT=Path('C:/dev/tools/godot-4.7.2/Godot_v4.7.2-stable_win64.exe')
def main(open_browser=True, start_http=True):
 out=ROOT/'recordings'/('judges-'+time.strftime('%Y%m%d-%H%M%S'));out.mkdir(parents=True)
 hidden=subprocess.STARTUPINFO();hidden.dwFlags|=subprocess.STARTF_USESHOWWINDOW;hidden.wShowWindow=0
 def start(name,cmd,visible=False):
  log=(out/(name+'.log')).open('w',encoding='utf-8')
  p=subprocess.Popen(cmd,cwd=ROOT,stdout=log,stderr=subprocess.STDOUT,startupinfo=None if visible else hidden)
  log.close();return p
 brain=start('brain',[sys.executable,'-u',str(ROOT/'brain/main.py'),'--config',str(ROOT/'brain/demo/judges.yaml'),'--brain',str(ROOT/'brain/demo/judges-brain.yaml'),'--tag','judges','--record-dir',str(out/'brain')])
 deadline=time.monotonic()+50
 while 'BRAIN up:' not in (out/'brain.log').read_text(encoding='utf-8'):
  if brain.poll() is not None or time.monotonic()>deadline:raise RuntimeError('BRAIN startup failed: '+str(out/'brain.log'))
  time.sleep(.2)
 godot=start('godot',[str(GODOT),'--path',str(SIM),'--','--lowfx','--config='+str(ROOT/'brain/demo/judges.yaml'),'--record='+out.name],True)
 http=start('http',[sys.executable,'-m','http.server','8000','--bind','0.0.0.0','--directory',str(ROOT/'panel copy')]) if start_http else None
 (out/'processes.json').write_text(json.dumps({'brain':brain.pid,'godot':godot.pid,'http':http.pid if http else None},indent=2))
 if open_browser:
  time.sleep(1);webbrowser.open('http://127.0.0.1:8000/?tc=1&delay=3&session='+out.name,new=2)
 print('Demo started:',out,flush=True)
 return out,brain,godot,http
if __name__=='__main__':main()
