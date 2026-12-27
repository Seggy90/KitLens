"""Offline reproduction of decisions, without model inference."""
import hashlib,json
from run import ROOT,EXPECTED,normalize,verdict,PROMPT

runs=json.loads((ROOT/'runs.json').read_text())
assert len(runs)==len(EXPECTED)
for i,r in enumerate(runs):
    assert r['image']==f'cases/{i}.png' and r['expected']==EXPECTED[i]
    assert hashlib.sha256((ROOT/r['image']).read_bytes()).hexdigest()==r['sha256']
    assert r['prompt']==PROMPT
    assert normalize(r['raw'])==r['normalized']
    assert verdict(r['raw'])==r['decision']
    assert verdict(EXPECTED[i])==r['target']
    print(r['image'],r['raw'],'->',r['decision'],'expected',r['target'])
print('Verified image hashes and replay consistency. This does not re-run the model.')
