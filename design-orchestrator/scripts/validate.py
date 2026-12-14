"""Read-only Design Orchestrator instruction checks. No external dependencies."""
from pathlib import Path
import re
import json
import sys

base = Path(__file__).resolve().parents[1]
errors = []
def check(ok, message):
    if not ok:
        errors.append(message)

main = (base / 'SKILL.md').read_text(encoding='utf8')
meta = re.match(r'^---\nname: design-orchestrator\ndescription: ([^<>\n]{1,1024})\n---\n# Design Orchestrator V3', main)
check(meta, 'Invalid skill header')
refs = {f.stem: f.read_text(encoding='utf8') for f in (base/'references').glob('*.md')}
linked = set(re.findall(r'references/([a-z-]+)\.md', main))
check(len(refs) >= 26 and set(refs) == linked, 'Missing or unlinked reference: '+str(set(refs)^linked))
for key, text in list(refs.items())+[('SKILL',main)]:
    check(text.strip(), 'Empty file: '+key)
    for rel in re.findall(r'(?:references|templates)/[\w-]+\.md', text):
        check((base/rel).is_file(), 'Broken link in '+key+': '+rel)
for name in 'COMPONENTS DECISIONS DESIGN PRODUCT REFERENCES RELEASES FEEDBACK REVIEW OUTCOMES'.split():
    f=base/'templates'/(name+'.md')
    check(f.is_file() and f.read_text().strip(), 'Missing template '+name)
for phrase in ['Audit-only means no edits','Design approval is not release approval','Mobbin is optional','only when the user names it','isolated preview']:
    check(phrase in main, 'Missing boundary: '+phrase)
weights=[int(v) for v in re.findall(r'\| (\d+)% \|',refs.get('quality-gate',''))]
check(len(weights)==10 and sum(weights)==100 and min(weights)>0, 'Invalid rubric')
cases=json.loads((base/'tests/scenarios.json').read_text(encoding='utf8'))
check(len(set(c[0] for c in cases))==len(cases)>=20, 'Missing or duplicate scenarios')
for prompt, expected, key, terms in cases:
    check(expected and terms and all(t.casefold() in refs.get(key,'').casefold() for t in terms), 'Check '+key+' for '+prompt)
if errors:
    sys.exit('\n'.join(errors))
print(f'PASS: {len(refs)} modules, 9 templates, {len(cases)} static scenario checks, rubric {sum(weights)}%')
