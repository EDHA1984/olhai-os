"""Confere a edição V2.3 do Olhaí OS. Executar na raiz com Python 3.9+."""
from pathlib import Path
from urllib.parse import unquote, urlsplit
from collections import Counter
import hashlib
import re
import subprocess

root = Path(__file__).resolve().parents[2]
arch = root / 'docs/architecture/v2.3'
gov = root / 'docs/governance'


def check(ok, message):
    if not ok:
        raise SystemExit('ERRO: ' + message)


def read(path):
    return path.read_text(encoding='utf-8')


def indexed_files():
    names = subprocess.check_output(['git', 'ls-files', '-z'], cwd=root)
    return {p for p in names.decode().split(chr(0)) if p}


def navigation(files):
    register = read(gov / 'DOCUMENT_REGISTER.md')
    entries = re.findall(r'^\| `([^`]+)` \|', register, re.M)
    expected = {p for p in files if p.startswith('docs/') or p.endswith('.md')}
    check(set(entries) == expected and len(entries) == len(expected),
          f'Inventário divergente ou repetido: {set(entries) ^ expected}')
    count = 0
    for name in sorted(expected):
        path = root / name
        check(path.is_file(), 'Ausente: ' + name)
        if path.suffix != '.md' or name.startswith('docs/archive/'):
            continue
        for url in re.findall(r'\]\(([^)]+)\)', read(path)):
            parts = urlsplit(url)
            if parts.scheme or not parts.path:
                continue
            dst = (path.parent / unquote(parts.path)).resolve()
            check(root in dst.parents or root == dst, 'Fora da raiz: ' + url)
            rel = dst.relative_to(root).as_posix()
            check(dst.exists() and (rel in files or any(f.startswith(rel+'/') for f in files)),
                  f'Link quebrado em {name}: {url}')
            check(not rel.startswith('docs/archive/') or name == 'docs/README.md',
                  'Referência ao arquivo histórico fora do guia: ' + name)
            count += 1
    check(read(root / 'CLAUDE.md').strip() == '@AGENTS.md', 'Importação de AGENTS.md')
    agents = read(root / 'AGENTS.md')
    check(re.findall(r'^## (\d+)\.', agents, re.M) == [f'{i:02}' for i in range(1,19)],
          'Seções de governança incompletas')
    log = read(gov / 'DECISION_LOG.md')
    ids = re.findall(r'^\| (DEC-\d+) \|', log, re.M)
    check(len(ids) == len(set(ids)) and {f"DEC-{n:02}" for n in range(1, 8)}.issubset(ids), 'Decisão duplicada ou ausente')
    for row in log.splitlines():
        if row.startswith('| DEC-'):
            fields = [v.strip() for v in row.split('|')[1:-1]]
            check(len(fields) == 4 and all(fields) and fields[1] in
                  {'Registrada','Pendente','Proposta','Homologada','Substituída'},
                  'Registro incompleto: ' + row)
    print(f'{len(entries)} itens inventariados, {count} destinos locais, {len(ids)} decisões')


def trace():
    base = (root / 'docs/product/specs/OLHAI_OS_BLUEPRINT_MASTER_V2_2.md').read_bytes()
    master = (arch / 'OLHAI_OS_BLUEPRINT_MASTER_V2_3.md').read_bytes()
    lines = base.decode().split('\n')
    check(base.count(b'\n') == 1833 and master.endswith(base + b'\n'), 'Divergência da base B na parte II')
    table = read(arch / 'REQUIREMENTS_TRACEABILITY_MATRIX.md')
    rows = [[v.strip() for v in line.split('|')[1:-1]] for line in table.splitlines()
            if re.match(r'^\| [\w-]+ \| L\d+ ', line)]
    check(len(rows) == len({r[0] for r in rows}) == 215, 'IDs repetidos ou ausentes')
    forward, reverse = set(), set()
    for row in rows:
        key, loc = row[:2]
        num = int(loc[1:])
        check(1 <= num <= len(lines) and key in lines[num-1], f'Origem inválida {key} {loc}')
        if len(row) == 10:
            check('[' + row[2] + ']' in lines[num-1], 'Prioridade divergente: ' + key)
            forward.update((key, ac) for ac in re.findall(r'AC\d+', row[6]))
        elif len(row) == 4:
            reverse.update((req, key) for req in re.findall(r'[A-Z0-9]+-\d+', row[3]))
    check(Counter(map(len, rows)) == {10:115, 4:76, 6:24}, 'Formato da matriz')
    check(forward == reverse and len(forward) == 310, 'Vínculos bidirecionais divergentes')
    for prefix, n, filename in [('AC',76,None),('H',24,None),('GZ-',18,None),
                                ('FF-',28,'ARCHITECTURE_FITNESS_TESTS.md'),
                                ('ADR-',18,'ARCHITECTURE_DECISION_RECORDS.md'),
                                ('ST-',28,'STRESS_TEST_MATRIX.md')]:
        source = read(arch / filename) if filename else table
        found = re.findall(r'^\| (' + prefix + r'\d+) ', source, re.M)
        wanted = {f'{prefix}{i:02}': 2 if prefix == 'FF-' else 1 for i in range(1,n+1)}
        check(Counter(found) == wanted, 'Catálogo divergente: ' + prefix)
    check('ST-26' in read(gov / 'DECISION_LOG.md'), 'Falta o vínculo complementar de ST-26')
    print('115 requisitos, 76 AC, 24 H, 310 vínculos, 18 GZ, 18 ADR, 28 FF, 28 ST')


def snapshot(files):
    frozen = {p for p in files if p.startswith('docs/architecture/v2.3/')}
    check(len(frozen) == 16, 'Pacote V2.3 incompleto')
    digest = hashlib.sha256()
    for name in sorted(frozen):
        digest.update(name.encode() + bytes(1) + hashlib.sha256((root / name).read_bytes()).digest())
    check(digest.hexdigest() == 'e0725dad74875ecdf6954864164c73ad3a17e3fc5dc2e444fddb0da2c554383b', 'A edição congelada V2.3 foi modificada')


if __name__ == '__main__':
    tracked = indexed_files()
    navigation(tracked)
    trace()
    snapshot(tracked)
    print('Integridade documental verificada. Aprovação e testes funcionais são independentes.')
