"""Translate only the labels in the scripted Disc 1 credits, preserving layout tags and names."""
import json, pathlib

R = pathlib.Path(__file__).parent
source = json.loads((R / 'disc1-formatted-texts.json').read_text())
path = R / 'translations.json'
d = json.loads(path.read_text())
terms = {
    'Cast':'Elenco', 'Staff':'Equipe', 'Original':'Original', 'Illustration':'Ilustracao',
    'Lead Artist':'Artista-chefe', 'Action Coordinator':'Coordenador de acao',
    'Coordination':'Coordenacao', 'Director':'Diretor', 'Producer':'Produtor',
    'Assistant':'Assistente', 'Supervisor':'Supervisor', 'Design':'Design',
    'Programmer':'Programador', 'Sound':'Som', 'Music':'Musica', 'Special Thanks':'Agradecimentos especiais',
    'Localization':'Localizacao', 'Voice':'Voz', 'Technical':'Tecnico',
}
for original in source:
    translated = original
    # Longer labels first prevents partial substitutions.
    for en in sorted(terms, key=len, reverse=True):
        translated = translated.replace(en, terms[en])
    d[original] = translated
path.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
print('formatted credits:', len(source))
