"""Compute only an interval between displayed timestamps; no attack-latency inference."""
from datetime import datetime
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parent
data = json.loads((root / 'explorer_observations.json').read_text(encoding='utf-8'))
rows = data['observations']
for row in rows:
    if not re.fullmatch(r'0x[0-9a-fA-F]{64}', row['hash']):
        raise ValueError('Invalid hash syntax')
start = datetime.fromisoformat(rows[0]['displayed_utc'])
end = datetime.fromisoformat(rows[1]['displayed_utc'])
seconds = int((end-start).total_seconds())
result = {'start_id':rows[0]['id'], 'end_id':rows[1]['id'],
          'interval_seconds':seconds, 'hours':seconds//3600,
          'minutes':seconds%3600//60, 'seconds':seconds%60,
          'interpretation':'Interval between provider-displayed timestamps only; not independently established exposure, detection or response latency.'}
(root / 'observation_interval.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps(result, indent=2))
