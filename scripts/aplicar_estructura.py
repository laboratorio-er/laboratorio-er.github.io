"""Aplica scripts/estructura.py: genera la tabla de títulos, reescribe SOLO el
frontmatter de cada publicación (el cuerpo no se toca), genera
src/data/estructura.json y las páginas índice de sección y subgrupo.
Uso: python3 scripts/aplicar_estructura.py [--solo-tabla]"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / 'src/content/docs'
sys.path.insert(0, str(ROOT / 'scripts'))
from estructura import SECCIONES  # noqa

def split(text):
    assert text.startswith('---\n')
    end = text.index('\n---\n', 3)
    return text[4:end], text[end + 5:]

def fm_get(fm, key):
    m = re.search(rf'^{key}:\s*(.*)$', fm, re.M)
    if not m:
        return None
    v = m.group(1).strip()
    if v.startswith('"'):
        return json.loads(v)
    return v.strip("'")

def sidebar_label(titulo):
    return re.sub(r'^Nivel \d+ · ', '', titulo)

def q(s):
    return json.dumps(s, ensure_ascii=False)

# ---------- recolectar ----------
filas = []
for s in SECCIONES:
    for gi, g in enumerate(s['grupos']):
        for i, (slug, tipo, titulo, serie, num, tot) in enumerate(g['entradas']):
            path = DOCS / f'{slug}.md'
            fm, body = split(path.read_text())
            orig = fm_get(fm, 'tituloOriginal') or fm_get(fm, 'title')
            filas.append(dict(slug=slug, path=path, fm=fm, body=body, tipo=tipo, titulo=titulo,
                              serie=serie, numero=num, total=tot, orig=orig,
                              seccion=s['slug'], seccionLabel=s['label'],
                              grupo=g['slug'], grupoLabel=g['label'], orden=len(filas) + 1))

# ---------- tabla ----------
lines = ['# Cambios de títulos', '',
         'Tabla para revisión. El cuerpo de cada publicación no cambia; solo el título mostrado, el tipo, la serie y el orden. El título original de WhatsApp queda en el frontmatter (`tituloOriginal`) y visible arriba de cada entrada.', '',
         '| # | Título original (WhatsApp) | Título nuevo | Tipo | Serie | Sección / subgrupo | URL (sin cambios) |',
         '|---|---|---|---|---|---|---|']
for f in filas:
    serie = f"{f['serie']} {f['numero']}/{f['total']}" if f['serie'] else ''
    esc = lambda t: (t or '').replace('|', '\\|')
    lines.append(f"| {f['orden']} | {esc(f['orig'])} | {esc(f['titulo'])} | {f['tipo']} | {esc(serie)} | {f['seccionLabel']} / {f['grupoLabel']} | `/{f['slug']}/` |")
lines += ['', 'Las páginas de Conceptos y Diagramas siguen existiendo en sus URLs, pero ya no aparecen en el menú ni en la portada. RB-1 y RB-2 se muestran dentro de Ribes → Actualizaciones conceptuales.', '']
(ROOT / 'scripts/cambios-titulos.md').write_text('\n'.join(lines))
print('tabla:', len(filas), 'filas')
if '--solo-tabla' in sys.argv:
    sys.exit(0)

# ---------- frontmatter ----------
for f in filas:
    fm = f['fm']
    keep = []
    skip_block = False
    for line in fm.splitlines():
        if re.match(r'^(title|tituloOriginal|tipo|serie|numero|total|seccion|grupo|cover|coverAlt|coverEnCuerpo|sidebar|pagefind):', line):
            skip_block = line.startswith('sidebar:') or line.startswith('pagefind:')
            continue
        if skip_block and (line.startswith(' ') or line.startswith('\t')):
            continue
        skip_block = False
        keep.append(line)
    new = [f"title: {q(f['titulo'])}", f"tituloOriginal: {q(f['orig'])}", f"tipo: {q(f['tipo'])}"]
    if f['serie']:
        new += [f"serie: {q(f['serie'])}", f"numero: {f['numero']}", f"total: {f['total']}"]
    new += [f"seccion: {q(f['seccion'])}", f"grupo: {q(f['grupoLabel'])}"]
    m = re.match(r'!\[([^\]]*)\]\((\.\./\.\./\.\./assets/portadas/[^)]+)\)', f['body'])
    if m:
        new += [f"cover: {q(m.group(2))}", f"coverAlt: {q(m.group(1))}", 'coverEnCuerpo: true']
    new += keep
    new += ['sidebar:', f"  order: {f['orden']}"]
    f['path'].write_text('---\n' + '\n'.join(new) + '\n---\n' + f['body'])

# ---------- JSON para config y componentes ----------
data = []
for s in SECCIONES:
    grupos = []
    for g in s['grupos']:
        grupos.append({'slug': g['slug'], 'label': g['label'], 'descripcion': g['descripcion'],
                       'pagina': f"{s['slug']}/{g['slug']}" if len(s['grupos']) > 1 else None,
                       'entradas': [{'slug': e[0], 'label': sidebar_label(e[2])} for e in g['entradas']]})
    data.append({'slug': s['slug'], 'label': s['label'], 'descripcion': s['descripcion'], 'grupos': grupos})
(ROOT / 'src/data').mkdir(exist_ok=True)
(ROOT / 'src/data/estructura.json').write_text(json.dumps(data, ensure_ascii=False, indent=1))

# ---------- índices ----------
for s in data:
    for old in (DOCS / s['slug'] / 'index.md', DOCS / s['slug'] / 'index.mdx'):
        if old.exists():
            old.unlink()
    (DOCS / s['slug'] / 'index.mdx').write_text(f"""---
title: {q(s['label'])}
description: {q(s['descripcion'])}
tipo: "Sección"
sidebar:
  order: 0
---

import IndiceSeccion from '../../../components/IndiceSeccion.astro';

<IndiceSeccion seccion={q(s['slug'])} />
""")
    for g in s['grupos']:
        if not g['pagina']:
            continue
        d = DOCS / g['pagina']
        d.mkdir(parents=True, exist_ok=True)
        (d / 'index.mdx').write_text(f"""---
title: {q(g['label'])}
description: {q(g['descripcion'])}
tipo: "Subgrupo"
seccion: {q(s['slug'])}
grupo: {q(s['label'])}
sidebar:
  order: 0
---

import IndiceSeccion from '../../../../components/IndiceSeccion.astro';

<IndiceSeccion seccion={q(s['slug'])} grupo={q(g['slug'])} />
""")
print('ok')
