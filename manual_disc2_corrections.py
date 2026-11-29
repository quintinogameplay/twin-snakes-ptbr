import json, pathlib
R = pathlib.Path(__file__).parent
p = R / 'translations-all-discs.json'
d = json.loads(p.read_text())
d['And with the CNTBT, that means that\nChina and India...'] = 'E com o CNTBT, isso significa que\na China e a India...'
d['You live in Alaska too. You know\nof the World Eskimo-Indian Olympics?'] = 'Voce tambem vive no Alasca. Conhece\nos Jogos Olimpicos Mundiais\nEsquimo-Indigenas?'
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
print('manual Disc 2 corrections: 2')
