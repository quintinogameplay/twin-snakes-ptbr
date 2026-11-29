"""Offline first draft for Disc 2 strings not already reviewed for Disc 1."""
import json, pathlib, re, textwrap, unicodedata
import ctranslate2, sentencepiece as sp

R = pathlib.Path(__file__).parent
base = json.loads((R / 'translations-disc1-with-local-drafts.json').read_text())
english = json.loads((R / 'disc2-english-resources.json').read_text())
out_path = R / 'translations-disc2-draft.json'
out = json.loads(out_path.read_text()) if out_path.exists() else {}
todo = [s for s in english if s not in base and s not in out and not re.search(r'\{[0-9A-F]{2,4}\}|%[-+0-9.]*[sdxfu]', s)]
todo.sort(key=len)
src = sp.SentencePieceProcessor(model_file=str(R / 'opus-model/source.spm'))
model = ctranslate2.Translator(str(R / 'opus-ct2-int8'), device='cpu', compute_type='int8', inter_threads=1, intra_threads=4)
def ascii(s):
    return ''.join(x for x in unicodedata.normalize('NFD', s) if unicodedata.category(x) != 'Mn').replace('’', "'").replace('“', '"').replace('”', '"').replace('—', '-').replace('…', '...')
for start in range(0, len(todo), 24):
    batch = todo[start:start + 24]
    outputs = model.translate_batch([['>>pob<<'] + src.encode(' '.join(x.split()), out_type=str) for x in batch], beam_size=2, max_batch_size=24, max_decoding_length=512, repetition_penalty=1.05)
    for original, result in zip(batch, outputs):
        tr = ascii(''.join(result.hypotheses[0]).replace('▁', ' ')).strip()
        for name, wrong in [('Snake', r'\b(?:cobra|serpente)\b'), ('Wolf', r'\blobo\b'), ('Raven', r'\bcorvo\b')]:
            if re.search(r'\b' + name + r'\b', original): tr = re.sub(wrong, name, tr, flags=re.I)
        tr = re.sub(r'engrenagem (?:de )?metal', 'Metal Gear', tr, flags=re.I)
        if '\n' in original:
            width = min(39, max(26, max(len(x) for x in original.splitlines())))
            tr = textwrap.fill(tr, width=width, break_long_words=False, break_on_hyphens=False) + ('\n' if original.endswith('\n') else '')
        out[original] = {'translation': tr, 'method': 'local-opus-mt-pob-draft', 'reviewed': False}
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n')
    print('translated', min(start + len(batch), len(todo)), '/', len(todo), flush=True)
