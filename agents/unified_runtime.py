import subprocess,sys,pathlib
sys.path.insert(0,str(pathlib.Path.home()/'phoenix-core/agents'))
from skill_runtime import activate
q=' '.join(sys.argv[1:]) or 'x402 payment'
print('=== FRONTIER 1853 ===')
for score,s in activate(q): print(f"ACTIVATE {s['name']} score={score}")
print('=== CONZY MASTER 5917 ===')
out=subprocess.run(['python3','ConZy-OS/conzy_skill_loader.py','search']+q.split(),capture_output=True,text=True,cwd=pathlib.Path.home()/'phoenix-core')
print('\n'.join(out.stdout.splitlines()[:5]) or out.stderr[:300])
