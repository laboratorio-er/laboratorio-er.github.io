"""Aplica scripts/estructura.py (árbol de secciones > carpetas > entradas):
- genera scripts/cambios-titulos.md,
- reescribe SOLO el frontmatter de cada publicación (el cuerpo no se toca),
- genera src/data/estructura.json (menú lateral e índices),
- regenera las páginas índice de sección y de carpeta.
Uso: python3 scripts/aplicar_estructura.py [--solo-tabla]"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / 'src/content/docs'
sys.path.insert(0, str(ROOT / 'scripts'))
from estructura import SECCIONES  # noqa

q = lambda s: json.dumps(s, ensure_ascii=False)

def split(text):
    end = text.index('\n---\n', 3)
    return text[4:end], text[end + 5:]

def fm_get(fm, key):
    m = re.search(rf'^{key}:\s*(.*)$', fm, re.M)
    if not m:
        return None
    v = m.group(1).strip()
    return json.loads(v) if v.startswith('"') else v.strip("'")

def label_de(ent):
    if ent.get('label'):
        return ent['label']
    t = re.sub(r'^Nivel \d+(?: · |, )', '', ent['titulo'])
    m = re.match(r'^(Acoplamiento|Alteración|Comparación|Extensión|Transformación): (.*)$', t)
    if m:
        t = m.group(2)
    return t[0].upper() + t[1:]

entradas, carpetas, arbol = [], [], []

def walk(nodo, page_path, migas, seccion):
    """Devuelve el nodo JSON para el menú."""
    if nodo['kind'] == 'entrada':
        ent = dict(nodo, migas=list(migas), seccion=seccion['slug'], seccionLabel=seccion['label'],
                   orden=len(entradas) + 1, ubicacion=' › '.join(m['label'] for m in migas))
        entradas.append(ent)
        hijos_migas = migas + [{'label': label_de(nodo), 'slug': nodo['slug']}]
        hijos = [walk(h, page_path, hijos_migas, seccion) for h in nodo['hijos']]
        return {'kind': 'entrada', 'slug': nodo['slug'], 'label': label_de(nodo), 'hijos': hijos}
    path = f"{page_path}/{nodo['slug']}" if nodo['kind'] == 'carpeta' else nodo['slug']
    mig = migas + [{'label': nodo['label'], 'slug': path}]
    hijos = [walk(h, path, mig, seccion) for h in nodo['hijos']]
    j = {'kind': nodo['kind'], 'slug': path, 'label': nodo['label'], 'descripcion': nodo['descripcion'],
         'obra': nodo.get('obra', False), 'nota': nodo.get('nota'), 'hijos': hijos}
    carpetas.append(dict(j, migas=migas, seccion=seccion['slug']))
    return j

for s in SECCIONES:
    arbol.append(walk(s, '', [], s))

# ---------- tabla ----------
for ent in entradas:
    fm, body = split((DOCS / f"{ent['slug']}.md").read_text())
    ent['orig'] = fm_get(fm, 'tituloOriginal') or fm_get(fm, 'title')
    ent['fm'], ent['body'] = fm, body
esc = lambda t: (t or '').replace('|', '\\|')
L = ['# Cambios de títulos y ubicación', '',
     'El cuerpo de cada publicación no cambia: solo el título mostrado, el tipo, la serie y la ubicación en el menú. El título original de WhatsApp queda en `tituloOriginal` y se muestra bajo el título. Ninguna URL cambió.', '',
     '| # | Título original (WhatsApp) | Título nuevo | Tipo | Serie | Ubicación (Autor › Obra › Nivel) | URL |',
     '|---|---|---|---|---|---|---|']
for ent in entradas:
    serie = f"{ent['serie']} {ent['numero']}/{ent['total']}" if ent['serie'] else ''
    L.append(f"| {ent['orden']} | {esc(ent['orig'])} | {esc(ent['titulo'])} | {ent['tipo']} | {esc(serie)} | {esc(ent['ubicacion'])} | `/{ent['slug']}/` |")
L += ['', 'Las páginas de Conceptos (`/conceptos/...`) siguen publicadas en sus URLs, pero no aparecen en el menú ni en la portada.', '']
(ROOT / 'scripts/cambios-titulos.md').write_text('\n'.join(L))
print('tabla:', len(entradas), 'entradas,', len(carpetas), 'carpetas/secciones')
if '--solo-tabla' in sys.argv:
    sys.exit(0)

# ---------- frontmatter ----------
CAMPOS = r'^(title|tituloOriginal|tipo|serie|numero|total|seccion|grupo|migas|cover|coverAlt|coverEnCuerpo|sidebar|pagefind):'
for ent in entradas:
    keep, skip = [], False
    for line in ent['fm'].splitlines():
        if re.match(CAMPOS, line):
            skip = True
            continue
        if skip and line.startswith((' ', '\t', '-')):
            continue
        skip = False
        keep.append(line)
    new = [f"title: {q(ent['titulo'])}", f"tituloOriginal: {q(ent['orig'])}", f"tipo: {q(ent['tipo'])}"]
    if ent['serie']:
        new += [f"serie: {q(ent['serie'])}", f"numero: {ent['numero']}", f"total: {ent['total']}"]
    new += [f"seccion: {q(ent['seccion'])}", f"grupo: {q(ent['migas'][-1]['label'])}", 'migas:']
    new += [f"  - label: {q(m['label'])}\n    slug: {q(m['slug'])}" for m in ent['migas']]
    cov = re.search(r'^cover:\s*(.*)$', ent['fm'], re.M)
    m = re.match(r'!\[([^\]]*)\]\((\.\./\.\./\.\./assets/portadas/[^)]+)\)', ent['body'])
    if m:
        new += [f"cover: {q(m.group(2))}", f"coverAlt: {q(m.group(1))}", 'coverEnCuerpo: true']
    elif cov:  # portada futura añadida a mano
        new += [f"cover: {cov.group(1)}"]
        ca = re.search(r'^coverAlt:\s*(.*)$', ent['fm'], re.M)
        if ca:
            new += [f"coverAlt: {ca.group(1)}"]
    new += keep + ['sidebar:', f"  order: {ent['orden']}"]
    (DOCS / f"{ent['slug']}.md").write_text('---\n' + '\n'.join(new) + '\n---\n' + ent['body'])

# ---------- JSON ----------
(ROOT / 'src/data').mkdir(exist_ok=True)
(ROOT / 'src/data/estructura.json').write_text(json.dumps(arbol, ensure_ascii=False, indent=1))

# ---------- índices ----------
for p in DOCS.rglob('index.mdx'):
    t = p.read_text()
    if 'IndiceSeccion' in t and p.parent != DOCS:
        p.unlink()
for p in sorted(DOCS.rglob('*'), reverse=True):
    if p.is_dir() and not any(p.iterdir()):
        p.rmdir()
for s in SECCIONES:
    for old in (DOCS / s['slug'] / 'index.md',):
        if old.exists():
            old.unlink()
for cp in carpetas:
    d = DOCS / cp['slug']
    d.mkdir(parents=True, exist_ok=True)
    rel = '../' * (cp['slug'].count('/') + 3)
    tipo = 'Sección' if cp['kind'] == 'seccion' else ('Obra' if cp['obra'] else 'Carpeta')
    mig = ''.join(f"\n  - label: {q(m['label'])}\n    slug: {q(m['slug'])}" for m in cp['migas'])
    (d / 'index.mdx').write_text(f"""---
title: {q(cp['label'])}
description: {q(cp['descripcion'])}
tipo: {q(tipo)}
seccion: {q(cp['seccion'])}
migas:{mig if mig else ' []'}
sidebar:
  order: 0
---

import IndiceSeccion from '{rel}components/IndiceSeccion.astro';

<IndiceSeccion nodo={q(cp['slug'])} />
""")
print('ok')
