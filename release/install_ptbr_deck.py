#!/usr/bin/env python3
"""Instala o patch PT-BR em cópias ISO dos RVZs originais do usuário."""
import base64, gzip, hashlib, importlib.util, json, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('rvz', ROOT / 'rvz.py')
rvz = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rvz)

with gzip.open(ROOT / 'ptbr-patch.json.gz', 'rt') as f:
    PATCH = json.load(f)

def find_disc(number):
    choices = sorted(ROOT.glob(f'*Disc {number}*.rvz'))
    if len(choices) != 1:
        raise RuntimeError(f'Coloque exatamente um RVZ do Disco {number} nesta pasta. Encontrados: {len(choices)}')
    return choices[0]

def install_disc(number):
    source = find_disc(number)
    output = ROOT / f'Twin Snakes PT-BR (Disc {number}).iso'
    if output.exists():
        print(f'Disco {number}: a cópia PT-BR já existe, mantendo-a: {output.name}')
        return output
    temporary = output.with_suffix('.iso.tmp')
    disc = rvz.Disc(str(source))
    try:
        with temporary.open('wb') as f:
            for offset in range(0, disc.iso_size, 4 * 1024 * 1024):
                f.write(disc.read(offset, min(4 * 1024 * 1024, disc.iso_size - offset)))
            for offset, original_hash, encoded in PATCH['discs'][str(number)]:
                replacement = base64.b64decode(encoded)
                if hashlib.sha256(disc.read(offset, len(replacement))).hexdigest() != original_hash:
                    raise RuntimeError(f'Disco {number}: este RVZ não é a versão esperada pelo patch.')
                f.seek(offset)
                f.write(replacement)
        with temporary.open('rb') as f:
            for offset, _, encoded in PATCH['discs'][str(number)]:
                replacement = base64.b64decode(encoded)
                f.seek(offset)
                if f.read(len(replacement)) != replacement:
                    raise RuntimeError(f'Disco {number}: falha na verificação da cópia.')
        temporary.replace(output)
        print(f'Disco {number}: criado e verificado: {output.name}')
        return output
    except Exception:
        temporary.unlink(missing_ok=True)
        raise

def configure(disc1, disc2):
    settings = pathlib.Path.home() / '.local/share/Twin Snakes Recomp/settings.ini'
    if not settings.exists():
        print('As cópias foram criadas. Abra o Twin Snakes Recomp uma vez e rode este instalador de novo para ativá-las.')
        return
    backup = settings.with_name('settings.before-ptbr.ini')
    if not backup.exists():
        shutil.copy2(settings, backup)
    values = {'disc_path': str(disc1), 'disc2_path': str(disc2)}
    lines = [line for line in settings.read_text().splitlines() if not any(line.startswith(key + '=') for key in values)]
    lines.extend(key + '=' + value for key, value in values.items())
    settings.write_text('\n'.join(lines) + '\n')
    print('Twin Snakes Recomp configurado para usar os discos PT-BR.')

try:
    configure(install_disc(1), install_disc(2))
except Exception as error:
    print(f'ERRO: {error}', file=sys.stderr)
    sys.exit(1)
