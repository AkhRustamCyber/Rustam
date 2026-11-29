"""Check integrity and reproduce results in a temporary copy, offline."""
from pathlib import Path
import hashlib, json, shutil, subprocess, sys, tempfile

root = Path(__file__).resolve().parent
manifest = json.loads((root / 'manifest.json').read_text(encoding='utf-8'))
for row in manifest['files']:
    if Path(row['name']).name != row['name']:
        raise ValueError('Manifest paths must be local filenames')
    raw = (root / row['name']).read_bytes()
    if len(raw) != row['bytes'] or hashlib.sha256(raw).hexdigest() != row['sha256']:
        raise ValueError('Integrity mismatch: '+row['name'])
with tempfile.TemporaryDirectory(prefix='binance-evidence-') as directory:
    temp = Path(directory)
    for row in manifest['files']:
        shutil.copyfile(root / row['name'], temp / row['name'])
    for script, output in [('normalize_timeline.py','timeline_utc.json'),('analyze_observations.py','observation_interval.json'),('source_dependency.py','source_dependency.json')]:
        subprocess.run([sys.executable, '-X', 'utf8', str(temp/script)],cwd=temp,check=True,capture_output=True,text=True)
        actual=json.loads((temp/output).read_text(encoding='utf-8'))
        expected=json.loads((temp/('expected_'+output)).read_text(encoding='utf-8'))
        if actual != expected:
            raise ValueError('Reproduction mismatch: '+output)
print('PASS: manifest integrity and all three outputs match expected JSON. This does not authenticate sources or reconstruct the incident.')
