import pathlib,json,re
R=pathlib.Path(__file__).parent
reviewed=json.loads((R/'translations.json').read_text());draft=json.loads((R/'translations-local-accepted.json').read_text());merged=dict(reviewed);flags=[]
for src,meta in draft.items():
 tr=meta['translation']
 if src in merged:continue
 issues=[]
 if '\u2047' in tr or '<unk>' in tr:issues.append('unknown token')
 if not tr.strip():issues.append('empty')
 if tr.count('>>') or tr.count('<<'):issues.append('language marker')
 if len(src)>60 and len(tr)<len(src)*.3:issues.append('suspiciously short')
 if len(tr)>len(src)*3+40:issues.append('suspiciously long')
 if re.search(r'(.{10,}?)\1\1',tr):issues.append('repetition')
 if issues:flags.append({'source':src,'translation':tr,'issues':issues})
 merged[src]=tr
(R/'translations-disc1-with-local-drafts.json').write_text(json.dumps(merged,ensure_ascii=False,indent=2)+'\n')
(R/'disc1-local-review-flags.json').write_text(json.dumps(flags,ensure_ascii=False,indent=2))
print('reviewed',len(reviewed),'draft',len(draft),'merged',len(merged),'flagged',len(flags))
