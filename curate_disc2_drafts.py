"""Keep Disc 2 English drafts, reject foreign-locale collisions, and flag weak output."""
import json, pathlib, re, textwrap
R = pathlib.Path(__file__).parent
draft = json.loads((R / 'translations-disc2-draft.json').read_text())
labels = json.loads((R / 'disc2-resource-languages.json').read_text())
base = json.loads((R / 'translations-disc1-with-local-drafts.json').read_text())
strong = re.compile(r"\b(?:you|your|yours|don't|doesn't|isn't|can't|won't|should|would|why|what|where|when|how|they|their|that's|this|these|those|it's|we're|he's|she's)\b", re.I)
accepted = {}; rejected = {}; flags = []
for src, meta in draft.items():
    clean = src.replace('MGS THE TWIN SNAKES', '').replace('METAL GEAR SOLID THE TWIN SNAKES', '')
    if labels.get(src) not in (None, 'ENGLISH') and not strong.search(clean):
        rejected[src] = {'language': labels.get(src), 'reason': 'Not English locale'}; continue
    tr = meta['translation']
    if 'START' in src: tr = re.sub(r'COME(?:<unk>|C|Ç)AR|INICIAR|INICIO', 'START', tr, flags=re.I)
    if 'Control Stick' in src: tr = re.sub(r'(?:bastao|vara|stick|alavanca) de (?:controle|controlo)', 'direcional', tr, flags=re.I)
    if '\n' in src:
        width=min(39,max(26,max(len(x) for x in src.splitlines())))
        tr=textwrap.fill(' '.join(tr.split()),width=width,break_long_words=False,break_on_hyphens=False)+ ('\n' if src.endswith('\n') else '')
    accepted[src] = {**meta, 'translation':tr}
    issues=[]
    if '<unk>' in tr or '\u2047' in tr: issues.append('unknown token')
    if len(src)>60 and len(tr)<len(src)*.3: issues.append('suspiciously short')
    if len(tr)>len(src)*3+40: issues.append('suspiciously long')
    if re.search(r'(.{10,}?)\1\1',tr): issues.append('repetition')
    if issues: flags.append({'source':src,'translation':tr,'issues':issues})
merged=dict(base)
for src,meta in accepted.items(): merged.setdefault(src,meta['translation'])
(R/'translations-disc2-accepted.json').write_text(json.dumps(accepted,ensure_ascii=False,indent=2)+'\n')
(R/'disc2-local-rejected-foreign.json').write_text(json.dumps(rejected,ensure_ascii=False,indent=2))
(R/'disc2-local-review-flags.json').write_text(json.dumps(flags,ensure_ascii=False,indent=2))
(R/'translations-all-discs.json').write_text(json.dumps(merged,ensure_ascii=False,indent=2)+'\n')
print('accepted',len(accepted),'rejected',len(rejected),'merged',len(merged),'flags',len(flags))
