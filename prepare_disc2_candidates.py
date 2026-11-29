"""Find English Disc 2 strings while retaining the completed Disc 1 dictionary."""
import collections, json, pathlib, re
from lingua import Language, LanguageDetectorBuilder

R = pathlib.Path(__file__).parent
c = json.loads((R / 'catalog2.json').read_text())
strings = {}
for group_name in ('codec', 'stage', 'demo'):
    for group in c[group_name]:
        entries = group['entries'] if 'entries' in group else [group]
        for entry in entries:
            text = entry.get('text', '')
            if text:
                strings.setdefault(text, 0)
                strings[text] += 1
langs = [Language.ENGLISH, Language.FRENCH, Language.GERMAN, Language.ITALIAN, Language.SPANISH, Language.PORTUGUESE]
detector = LanguageDetectorBuilder.from_languages(*langs).build()
candidates = []
for text in strings:
    cleaned = re.sub(r'\{[A-Fa-f0-9]{2,4}\}', ' ', text).replace('\n', ' ')
    if re.search(r'[\u3040-\u30ff\u3400-\u9fff]', cleaned) or len(re.findall('[A-Za-z]', cleaned)) < 3:
        continue
    if sum(map(len, re.findall(r'\{[A-Fa-f0-9]{2,4}\}', text))) > len(text) * .2:
        continue
    candidates.append((text, cleaned))
results = detector.detect_languages_in_parallel_of([x[1] for x in candidates])
labels = {text: language.name if language else None for (text, _), language in zip(candidates, results)}
strong = re.compile(r"\b(?:the|you|your|yours|don't|doesn't|isn't|can't|won't|should|would|why|what|where|when|how|they|their|that's|this|these|those|we|our|he|she|is|are)\b", re.I)
english = {text: strings[text] for text in strings if labels.get(text) == 'ENGLISH' or strong.search(text)}
(R / 'disc2-resource-languages.json').write_text(json.dumps(labels, ensure_ascii=False, indent=2))
(R / 'disc2-english-resources.json').write_text(json.dumps(english, ensure_ascii=False, indent=2))
(R / 'disc2-unique-resources.json').write_text(json.dumps(strings, ensure_ascii=False, indent=2))
base = json.loads((R / 'translations-disc1-with-local-drafts.json').read_text())
print('unique', len(strings), 'english candidates', len(english), 'already translated', sum(x in base for x in english))
print(collections.Counter(labels.values()))
