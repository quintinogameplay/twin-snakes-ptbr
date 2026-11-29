"""Translate the two long Previous Operations entries in short, stable segments.

The local model loses context and begins repeating words on a multi-page input.
This keeps each sentence-sized segment below that failure threshold.
"""
import json, pathlib, re, textwrap, unicodedata
import ctranslate2
import sentencepiece as sp

R = pathlib.Path(__file__).parent
flags = json.loads((R / 'disc1-local-review-flags.json').read_text())
d_path = R / 'translations.json'
d = json.loads(d_path.read_text())
src = sp.SentencePieceProcessor(model_file=str(R / 'opus-model/source.spm'))
model = ctranslate2.Translator(str(R / 'opus-ct2-int8'), device='cpu', compute_type='int8', inter_threads=1, intra_threads=4)

def plain(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').replace('’', "'").replace('“', '"').replace('”', '"').replace('—', '-').replace('…', '...')

for item in flags:
    original = item['source']
    flat = ' '.join(original.split())
    # The two entries consist of prose; only split at likely sentence ends.
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z\"])', flat)
    translated = []
    for i in range(0, len(parts), 16):
        batch = parts[i:i + 16]
        outputs = model.translate_batch([['>>pob<<'] + src.encode(x, out_type=str) for x in batch], beam_size=4, max_batch_size=16, max_decoding_length=180, repetition_penalty=1.08)
        translated.extend(plain(''.join(o.hypotheses[0]).replace('▁', ' ')).strip() for o in outputs)
    text = ' '.join(translated)
    # Preserve game names that the generic model may translate literally.
    text = re.sub(r'Engrenagem (?:de )?Metal', 'Metal Gear', text, flags=re.I)
    text = re.sub(r'\bCobra Solida\b', 'Solid Snake', text, flags=re.I)
    text = re.sub(r'\bGrande Chefe\b', 'Big Boss', text, flags=re.I)
    text = re.sub(r'\bCeu Exterior\b', 'Outer Heaven', text, flags=re.I)
    d[original] = '\n'.join(textwrap.wrap(text, width=37, break_long_words=False, break_on_hyphens=False)) + '\n'
    print(len(parts), len(original), len(d[original]))

d_path.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
