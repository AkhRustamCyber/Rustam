"""Subtract recorded UTC labels; never infer an exposure or response window."""
from datetime import datetime, timedelta
from pathlib import Path
import json, re

root = Path(__file__).resolve().parent
rows = json.loads((root / 'explorer_observations.json').read_text(encoding='utf-8'))['observations']
indexed = {row['id']:row for row in rows}
if len(indexed) != len(rows) or set(indexed) != {'TX1', 'TX3'}:
    raise ValueError('Require exactly the two unique recorded observations')
for row in rows:
    if not re.fullmatch(r'0x[0-9a-fA-F]{64}', row['hash']):
        raise ValueError('Invalid hash syntax, not a cryptographic transaction check')
start = datetime.fromisoformat(indexed['TX1']['displayed_utc'])
end = datetime.fromisoformat(indexed['TX3']['displayed_utc'])
if start.utcoffset() != timedelta(0) or end.utcoffset() != timedelta(0):
    raise ValueError('Require explicitly timezone-aware UTC timestamps')
delta = (end-start).total_seconds()
if delta < 0 or delta != int(delta):
    raise ValueError('Require a nonnegative whole-second interval')
seconds = int(delta)
result = {'start_id':'TX1', 'end_id':'TX3', 'interval_seconds':seconds,
          'hours':seconds//3600, 'minutes':seconds%3600//60, 'seconds':seconds%60,
          'interpretation':'Interval between provider-displayed timestamps only; not independently established exposure, detection or response latency.'}
(root / 'observation_interval.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps(result, indent=2))
