"""Normalize recorded labels using the explicitly pinned tzdata package."""
from datetime import datetime, timezone
from importlib.metadata import version
from importlib.resources import files
from zoneinfo import ZoneInfo
from pathlib import Path
import json

root = Path(__file__).resolve().parent
if version('tzdata') != '2026.6':
    raise RuntimeError('Install the pinned requirements: tzdata==2026.6')
inputs = json.loads((root / 'timeline_inputs.json').read_text(encoding='utf-8'))
records = []
for row in inputs:
    # Read the package file directly; never fall back to an OS timezone database.
    resource = files('tzdata.zoneinfo').joinpath(*row['zone'].split('/'))
    with resource.open('rb') as stream:
        zone = ZoneInfo.from_file(stream, key=row['zone'])
    parsed = datetime.fromisoformat(row['reported_time'])
    if parsed.tzinfo is not None:
        raise ValueError('Inputs must retain their local time label without an offset')
    local = parsed.replace(tzinfo=zone)
    records.append({'id':row['id'], 'reported_time':row['reported_time'],
                    'zone_assumption':row['zone'],
                    'utc':local.astimezone(timezone.utc).isoformat()})
result = {'tzdata_version':version('tzdata'), 'records':records,
          'limitation':'Reported times only; source labels mapped to named IANA zones. No raw transaction verification.'}
(root / 'timeline_utc.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps(result, indent=2))
