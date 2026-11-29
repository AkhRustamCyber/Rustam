"""Audit source dependence, not confidence, truth or intervention effects."""
from pathlib import Path
import json

root = Path(__file__).resolve().parent
claims = json.loads((root / 'claim_matrix.json').read_text(encoding='utf-8'))
if len(claims) != 8 or len({c['id'] for c in claims}) != 8:
    raise ValueError('Expected eight unique recorded claims')
scenarios = {'baseline':set(), 'without_company':{1}, 'without_bitquery':{8,9,10}}
results = {}
for name, excluded in scenarios.items():
    results[name] = [
       {'id':c['id'],
        'assertion_sources_remaining':sorted(set(c['assertion_sources'])-excluded),
        'protocol_sources_remaining':sorted(set(c['protocol_sources'])-excluded),
        'retained_field_sources_remaining':sorted(set(c['retained_field_sources'])-excluded)}
       for c in claims]
result = {'scenarios':results, 'limitation':'Source counts and remaining references do not establish independent origins, confidence or truth.'}
(root / 'source_dependency.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps(result, indent=2))
