"""Normalize published time labels; this does not verify any transaction."""
from datetime import datetime, timezone
from importlib.metadata import version
import json
from pathlib import Path
from zoneinfo import ZoneInfo

rows = [
    ('T4_start', '2026-10-29T17:05', 'America/Sao_Paulo'),
    ('T4_end', '2026-10-29T17:09', 'America/Sao_Paulo'),
    ('T5_approximate', '2026-10-29T16:20', 'America/New_York'),
    ('T6', '2026-10-29T20:56', 'America/Sao_Paulo'),
    ('T7', '2026-10-29T21:10', 'America/Sao_Paulo'),
]
records = []
for claim, reported, zone in rows:
    local = datetime.fromisoformat(reported).replace(tzinfo=ZoneInfo(zone))
    records.append({'id': claim, 'reported_time': reported, 'zone_assumption': zone,
                    'utc': local.astimezone(timezone.utc).isoformat()})
result = {'tzdata_version': version('tzdata'), 'records': records,
          'limitation': 'Reported times only; source labels mapped to named IANA zones. No raw transaction verification.'}
dest = Path(__file__).resolve().parent / 'timeline_utc.json'
dest.write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps(result, indent=2))
