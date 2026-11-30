#!/usr/bin/env python3
"""Extrae las publicaciones del PDF de Laboratorio E<->R a Markdown para Starlight.

No reescribe ni resume el texto: solo lo convierte a Markdown limpio
(títulos, listas, negritas, enlaces, notas al pie e imágenes).
"""
from __future__ import annotations

import hashlib
import re
import shutil
import unicodedata
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import fitz  # PyMuPDF

PDF = Path(
    "/home/box/agent-data/agents/463eb994-b284-4c5d-a69d-4e654484d6d5/attachments/"
    "b9132123282294bdec5ea7b980afdd61e8a826264593570793f6b6082808c04a.pdf"
)
ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "src" / "content" / "docs"
ASSETS = ROOT / "src" / "assets" / "imagenes"
IMG_SRC = Path("/tmp/pdfextract/images")

# Colores del PDF (Skia redondea #5b2986 a 0x5b2a86)
PURPLE = 0x5B2A86
TITLE_DARK = 0x2C2C2C
BODY = 0x1A1A1A
CAPTION = 0x555555
FOOTER = 0x666666

SECTIONS = {
    "bienvenida": ("Inicio", "inicio"),
    "I. Kantor": ("I. Kantor", "kantor"),
    "II. Temas": ("II. Temas", "temas"),
    "III. Análisis Contingencial": ("III. Análisis Contingencial", "analisis-contingencial"),
    "IV. Ribes": ("IV. Ribes", "ribes"),
    "V. Roca": ("V. Roca", "roca"),
    "Cierre": ("Cierre", "cierre"),
    "VI. Diagramas RB-1 y RB-2": ("VI. Diagramas", "diagramas"),
    "Anexos": ("Anexos", "anexos"),
}

# Publicaciones que el PDF no rotuló con el estilo de título (12.5 pt).
# Se identifican por (página, y mínima del primer renglón del cuerpo).
SPECIAL_STARTS = [
    # (page, y, title, slug_hint)
]


def yaml_str(s: str) -> str:
    s = s.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{s}"'


def slugify(text: str) -> str:
    text = re.sub(
        r"^\[(Libro|Artículo|Concepto|Comentario Admin|Comentario de un seguidor|Por definir|Enlace|Cita|Historia)\]\s*",
        "",
        text,
    )
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text[:80].strip("-") or "publicacion"


def escape_md_text(s: str) -> str:
    """Evita que 'E<->R' u otros '<' se interpreten como HTML."""
    return s.replace("<", "&lt;")


def looks_url(s: str) -> bool:
    t = s.strip()
    return t.startswith("http://") or t.startswith("https://")


def color_of(span) -> int:
    return int(span["color"])


def is_purple(c: int) -> bool:
    # tolerancia por redondeo
    r, g, b = (c >> 16) & 255, (c >> 8) & 255, c & 255
    return abs(r - 0x5B) < 8 and abs(g - 0x2A) < 12 and abs(b - 0x86) < 8


def is_footer(text: str) -> bool:
    return text.startswith("Laboratorio E") and "página" in text


def inline_md(spans) -> str:
    """Reconstruye un renglón con negritas y enlaces, sin reescribir el texto."""
    parts: list[str] = []
    for s in spans:
        raw = s["text"]
        if raw == "":
            continue
        # Conservar espacios del span; formatear solo el contenido no vacío
        # de los extremos.
        leading = re.match(r"^\s*", raw).group(0)
        trailing = re.search(r"\s*$", raw).group(0)
        core = raw[len(leading) : len(raw) - len(trailing) if trailing else len(raw)]
        if not core:
            parts.append(raw)
            continue
        bold = "Bold" in s["font"] or (s.get("flags", 0) & 16)
        urlish = looks_url(core) or (is_purple(color_of(s)) and looks_url(core.replace(" ", "")))
        # URLs a veces parten en dos renglones; aquí solo el span actual.
        if looks_url(core):
            core_esc = core.strip()
            core = f"[{core_esc}]({core_esc})"
        else:
            core = escape_md_text(core)
            if bold:
                core = f"**{core}**"
        parts.append(leading + core + trailing)
    text = "".join(parts)
    # Colapsar espacios raros de justificación: no, el PDF ya trae espacios simples
    # en pymupdf. Solo recortar extremos.
    return text.strip()


def raw_line(spans) -> str:
    return "".join(s["text"] for s in spans).strip()


@dataclass
class Item:
    kind: str  # title, body, section, kicker, caption, footnote, image, rule
    page: int
    y: float
    y1: float
    x: float
    x1: float
    text: str = ""
    raw: str = ""
    image: str | None = None  # filename in assets
    caption: str = ""


@dataclass
class Post:
    title: str
    section_key: str
    page_start: int
    items: list[Item] = field(default_factory=list)
    order: int = 0
    slug: str = ""
    description: str = ""


def collect_bullets(page) -> list[tuple[float, float]]:
    """Centros aproximados de los cuadritos de viñeta."""
    bullets = []
    for d in page.get_drawings():
        r = d["rect"]
        if 2.0 <= r.width <= 5.0 and 2.0 <= r.height <= 5.0 and r.x0 < 58:
            bullets.append((r.x0, r.y0))
    return bullets


def near_bullet(x: float, y: float, bullets) -> bool:
    for bx, by in bullets:
        if abs(y - by) < 8 and bx < x:
            return True
    return False


def extract_images(doc) -> list[Item]:
    """Asocia cada imagen del PDF con su archivo y pie de foto."""
    # pdfimages order matches get_image_info document order
    files = sorted(IMG_SRC.glob("img-*.jpg"))
    items: list[Item] = []
    idx = 0
    for i, page in enumerate(doc):
        infos = page.get_image_info()
        lines = []
        for b in page.get_text("dict")["blocks"]:
            if b["type"] != 0:
                continue
            for l in b["lines"]:
                t = raw_line(l["spans"])
                if not t or is_footer(t):
                    continue
                s0 = l["spans"][0]
                lines.append((l["bbox"][1], t, round(s0["size"], 1), s0["font"]))
        for n, info in enumerate(infos):
            if idx >= len(files):
                break
            src = files[idx]
            y1 = info["bbox"][3]
            cap = ""
            after = [ln for ln in lines if ln[0] >= y1 - 2]
            after.sort()
            if after and after[0][2] <= 9.5 and "Sans" in after[0][3]:
                cap = after[0][1]
            # nombre estable
            slug = slugify(cap) if cap else f"imagen-p{i+1}-{n+1}"
            name = f"p{i+1:03d}-{slug}.jpg"
            items.append(
                Item(
                    kind="image",
                    page=i + 1,
                    y=info["bbox"][1],
                    y1=y1,
                    x=info["bbox"][0],
                    x1=info["bbox"][2],
                    image=name,
                    caption=cap,
                    raw=str(src),
                )
            )
            idx += 1
    return items


def is_title_span(span) -> bool:
    font = span["font"]
    return (
        "LiberationSans-Bold" in font
        and abs(span["size"] - 12.5) < 0.4
        and not is_purple(color_of(span))
        and color_of(span) in (TITLE_DARK, 0x2B2B2B)
    )


def is_title_style(span) -> bool:
    """Compat: un span concreto tiene estilo de título."""
    return is_title_span(span)


def line_is_title(spans) -> bool:
    """Un renglón es título si el texto principal va en Sans-Bold 12.5.

    Algunos títulos empiezan o terminan con un símbolo Type3 (◆, ◇)
    que no es LiberationSans; hay que ignorar esos spans decorativos.
    """
    text_spans = [
        s
        for s in spans
        if "LiberationSans" in s["font"] or "DejaVuSans" in s["font"]
    ]
    if not text_spans:
        # ¿solo Type3 + texto en el propio Type3? no contar como título
        return False
    titleish = [s for s in text_spans if is_title_span(s)]
    # basta con que el texto visible esté en estilo título
    title_len = sum(len(s["text"].strip()) for s in titleish)
    other_len = sum(len(s["text"].strip()) for s in text_spans if s not in titleish)
    return title_len > 0 and title_len >= other_len


def is_section_style(span) -> bool:
    return "LiberationSans-Bold" in span["font"] and span["size"] >= 19 and is_purple(color_of(span))


def is_kicker_style(span) -> bool:
    return "LiberationSans" in span["font"] and "Bold" not in span["font"] and abs(span["size"] - 10.5) < 0.4


def is_caption_style(span) -> bool:
    return "LiberationSans" in span["font"] and span["size"] <= 9.5 and not is_footer(span.get("text", "x"))


def is_footnote_style(span) -> bool:
    # "Nota editorial:" 10pt
    return abs(span["size"] - 10.0) < 0.4


def parse_document(doc) -> tuple[list[Item], list[Item]]:
    images = extract_images(doc)
    items: list[Item] = []
    img_by_page: dict[int, list[Item]] = defaultdict(list)
    for im in images:
        img_by_page[im.page].append(im)

    for i, page in enumerate(doc):
        pno = i + 1
        if pno < 3:
            continue  # portada e índice
        bullets = collect_bullets(page)
        # merge text lines on same y
        raw_lines = []
        for b in page.get_text("dict")["blocks"]:
            if b["type"] != 0:
                continue
            for l in b["lines"]:
                spans = l["spans"]
                text = raw_line(spans)
                if not text or is_footer(text):
                    continue
                raw_lines.append((l["bbox"], spans, text))

        # incluir imágenes de esta página en el flujo
        pending_imgs = list(img_by_page.get(pno, []))

        events: list[Item] = []
        for bbox, spans, text in raw_lines:
            s0 = spans[0]
            y, y1, x, x1 = bbox[1], bbox[3], bbox[0], bbox[2]
            kind = "body"
            if is_section_style(s0):
                kind = "section"
            elif line_is_title(spans):
                kind = "title"
            elif is_kicker_style(s0) and x < 50:
                kind = "kicker"
            elif is_caption_style(s0) and color_of(s0) == CAPTION:
                kind = "caption"
            elif text.startswith("Nota editorial") or (
                is_footnote_style(s0)
                and "LiberationSerif" in s0["font"]
            ) or (
                is_footnote_style(s0) and "Nota editorial" in text
            ):
                kind = "footnote"
            # Viñeta
            md = inline_md(spans)
            # marcar listas
            if kind == "body" and (x >= 58 or near_bullet(x, y, bullets)):
                kind = "list"
            ev = Item(kind=kind, page=pno, y=y, y1=y1, x=x, x1=x1, text=md, raw=text)
            events.append(ev)

        # fusionar renglones de un mismo título (wrap)
        merged: list[Item] = []
        for ev in events:
            if (
                merged
                and ev.kind == "title"
                and merged[-1].kind == "title"
                and ev.page == merged[-1].page
                and ev.y - merged[-1].y1 <= 6
            ):
                merged[-1].text = (merged[-1].text + " " + ev.text).strip()
                merged[-1].raw = (merged[-1].raw + " " + ev.raw).strip()
                merged[-1].y1 = ev.y1
                continue
            if (
                merged
                and ev.kind == "kicker"
                and merged[-1].kind == "kicker"
                and ev.page == merged[-1].page
                and ev.y - merged[-1].y1 <= 8
            ):
                merged[-1].text = (merged[-1].text + " " + ev.text).strip()
                merged[-1].raw = (merged[-1].raw + " " + ev.raw).strip()
                merged[-1].y1 = ev.y1
                continue
            if (
                merged
                and ev.kind == "footnote"
                and merged[-1].kind == "footnote"
            ):
                merged[-1].text = (merged[-1].text + " " + ev.text).strip()
                merged[-1].raw = (merged[-1].raw + " " + ev.raw).strip()
                merged[-1].y1 = ev.y1
                continue
            if (
                merged
                and ev.kind == "section"
                and ev.raw.startswith(merged[-1].raw[:8] if merged[-1].kind == "section" else "___")
            ):
                # no debería pasar
                pass
            merged.append(ev)

        # insertar imágenes en orden y (antes de su pie)
        all_ev = merged + pending_imgs
        all_ev.sort(key=lambda e: (e.y, e.x))
        items.extend(all_ev)

    return items, images


def section_key_from_title(text: str) -> str | None:
    t = text.strip()
    if t == "Bienvenida":
        return "bienvenida"
    for key in SECTIONS:
        if t == key or t.startswith(key):
            return key
    # "IV. Ribes — ..." no aplica, the heading is just "IV. Ribes"
    return None


BODY_TAG_NEW_POST = re.compile(
    r"^\[(Historia)\]\s*EL MENTALISMO",
)


def split_posts(items: list[Item]) -> list[Post]:
    posts: list[Post] = []
    current_section = "bienvenida"
    current: Post | None = None

    def start(title: str, page: int, section: str | None = None) -> Post:
        nonlocal current
        if current and not current.items and current.title in ("Enlaces", "Sobre el canal"):
            # vacío, descartar
            if current in posts:
                posts.remove(current)
        p = Post(title=title, section_key=section or current_section, page_start=page)
        posts.append(p)
        current = p
        return p

    i = 0
    seen_ac_intro = False
    seen_cierre_enlaces = False
    seen_sobre_canal = False

    while i < len(items):
        ev = items[i]
        if ev.kind == "section":
            key = section_key_from_title(ev.raw)
            if key:
                current_section = key
                if key == "bienvenida":
                    start("Bienvenida", ev.page, key)
                    # no incluir el título de sección en el cuerpo
                elif key == "Anexos":
                    start("Anexos", ev.page, key)
                # otras secciones: el encabezado editorial no es una publicación
                i += 1
                # saltar kicker
                if i < len(items) and items[i].kind == "kicker":
                    # guardar kicker como descripción si acabamos de abrir bienvenida/anexos
                    if current and current.section_key == key and current.title in (
                        "Bienvenida",
                        "Anexos",
                    ):
                        current.description = items[i].raw
                    i += 1
                    continue
                continue

        # Enlaces del cierre (títulos morados que son URLs)
        if (
            current_section == "Cierre"
            and ev.kind == "body"
            and ev.raw.startswith("http")
            and not seen_cierre_enlaces
            and (current is None or current.section_key != "Cierre" or current.title != "Enlaces")
        ):
            # actually these are 12.5 purple, classified as body (not title because purple)
            start("Enlaces", ev.page)
            seen_cierre_enlaces = True
            current.items.append(ev)
            i += 1
            continue

        # Título de publicación
        if ev.kind == "title":
            start(ev.raw.strip(), ev.page)
            i += 1
            continue

        # Introducción del AC (sin estilo de título)
        if (
            current_section.startswith("III.")
            and not seen_ac_intro
            and ev.kind in ("body", "list")
            and ev.raw.startswith("[Concepto] Análisis Contingencial")
        ):
            title = ev.raw
            # puede continuar en el siguiente renglón
            if i + 1 < len(items) and items[i + 1].kind == "body" and items[i + 1].page == ev.page:
                if items[i + 1].raw.endswith("?") or items[i + 1].raw[0].islower():
                    title = (title + " " + items[i + 1].raw).strip()
                    start(title, ev.page)
                    seen_ac_intro = True
                    i += 2
                    continue
            start(title, ev.page)
            seen_ac_intro = True
            i += 1
            continue

        # Mentalismo: etiqueta en cuerpo
        if ev.kind in ("body", "list") and BODY_TAG_NEW_POST.search(ev.raw):
            start(ev.raw.strip(), ev.page)
            i += 1
            continue

        # Sobre el canal: texto de p175 sin título, después de la imagen de p174
        if (
            ev.page == 175
            and ev.kind in ("body", "list")
            and not seen_sobre_canal
            and ev.raw.startswith("Una de las razones")
        ):
            start("Sobre el canal", ev.page)
            seen_sobre_canal = True
            current.items.append(ev)
            i += 1
            continue

        # kicker de sección suelto: no va al cuerpo de una publicación
        if ev.kind == "kicker":
            i += 1
            continue

        if current is None:
            # contenido huérfano (no debería)
            start("(Sin título)", ev.page)
        assert current is not None
        current.items.append(ev)
        i += 1

    # numerar
    by_sec: dict[str, int] = defaultdict(int)
    for p in posts:
        by_sec[p.section_key] += 1
        p.order = by_sec[p.section_key]
    return posts


TREE_START = re.compile(r"^[│├└┌┐┘┤┴┬─|]")


def items_to_markdown(post: Post) -> str:
    """Convierte los ítems de una publicación a Markdown, sin reescribir."""
    out: list[str] = []
    para: list[str] = []
    para_kind: str | None = None  # body, list, tree

    def flush():
        nonlocal para, para_kind
        if not para:
            para_kind = None
            return
        if para_kind == "tree":
            out.append("```")
            out.extend(para)
            out.append("```")
            out.append("")
        elif para_kind == "list":
            for line in para:
                out.append(f"- {line}")
            out.append("")
        else:
            # unir renglones de un mismo párrafo
            text = " ".join(para)
            text = re.sub(r"\*\*\s+\*\*", " ", text)
            text = re.sub(r" +", " ", text)
            # encabezado interno: párrafo corto completamente en negrita
            if (
                len(text) <= 90
                and text.startswith("**")
                and text.endswith("**")
                and text.count("**") == 2
                and "\n" not in text
            ):
                inner = text[2:-2].strip()
                out.append(f"### {inner}")
                out.append("")
            else:
                out.append(text)
                out.append("")
        para = []
        para_kind = None

    prev: Item | None = None
    i = 0
    items = post.items
    while i < len(items):
        ev = items[i]
        if ev.kind == "image":
            flush()
            # pie puede venir como item caption siguiente; también está en ev.caption
            cap = ev.caption
            alt = escape_md_text(cap or ev.image or "Imagen")
            # ruta relativa desde src/content/docs/<seccion>/archivo.md
            rel = f"../../../assets/imagenes/{ev.image}"
            out.append(f"![{alt}]({rel})")
            out.append("")
            if cap:
                out.append(f"*{escape_md_text(cap)}*")
                out.append("")
            # si el siguiente ítem es el mismo pie, saltarlo
            if i + 1 < len(items) and items[i + 1].kind == "caption" and items[i + 1].raw == cap:
                i += 1
            i += 1
            prev = ev
            continue

        if ev.kind == "caption":
            # pie huérfano (sin imagen previa en este post): conservarlo
            flush()
            out.append(f"*{ev.text}*")
            out.append("")
            i += 1
            prev = ev
            continue

        if ev.kind == "footnote":
            flush()
            ft = ev.text
            ft = re.sub(r"^(\*\*)?Nota editorial:(\*\*)?\s*", "", ft).strip()
            ft = re.sub(r"\*\*\s*\*\*", "", ft).strip()
            out.append(f"> **Nota editorial:** {ft}")
            out.append("")
            i += 1
            prev = ev
            continue

        if ev.kind in ("section", "kicker", "title"):
            # no deberían llegar al cuerpo
            i += 1
            continue

        # árbol ASCII
        raw0 = ev.raw.lstrip()
        is_tree = bool(TREE_START.match(raw0)) or raw0 in {"│", "|"}
        # "Límite de Campo" seguido de árbol: incluirlo en el bloque
        kind = "tree" if is_tree else ("list" if ev.kind == "list" else "body")

        # ¿nuevo párrafo?
        new = False
        if para_kind is None:
            new = True
        elif kind != para_kind:
            new = True
        elif prev is not None:
            gap = ev.y - prev.y1
            full = prev.x1 >= 500  # renglón casi al margen derecho = continúa

            def join_md(a: str, b: str) -> str:
                s = a + " " + b
                # unir negritas partidas por el salto de renglón
                s = re.sub(r"\*\*\s+\*\*", " ", s)
                return s

            if ev.page != prev.page:
                ends_open = not prev.raw.rstrip().endswith((".", ":", "!", "?", "»", "”", '"'))
                if kind == para_kind and kind == "body" and (full or (ends_open and full)):
                    new = False
                elif kind == "list" and para_kind == "list":
                    if full and para:
                        para[-1] = join_md(para[-1], ev.text)
                        prev = ev
                        i += 1
                        continue
                    new = False
                elif kind == "tree" and para_kind == "tree":
                    new = False
                else:
                    new = True
            else:
                if kind == "tree":
                    new = False
                elif kind == "list":
                    # wrap del mismo ítem solo si el renglón anterior estaba lleno
                    if gap <= 5.5 and full and para:
                        para[-1] = join_md(para[-1], ev.text)
                        prev = ev
                        i += 1
                        continue
                    new = False  # otro ítem
                else:
                    if gap <= 6.0 and full:
                        new = False  # wrap de párrafo
                    else:
                        new = True

        if new:
            flush()
            para_kind = kind
            # si una línea "Límite de Campo" precede al árbol, reabrir como tree
            if kind == "tree" and out and not out[-1].startswith("```"):
                pass
            para.append(ev.text)
        else:
            if kind == "list" or kind == "tree":
                para.append(ev.text)
            else:
                para.append(ev.text)
        prev = ev
        i += 1

    flush()
    # limpiar líneas vacías repetidas
    text = "\n".join(out)
    text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
    return text


def unique_slugs(posts: list[Post]) -> None:
    used: dict[str, int] = {}
    for p in posts:
        base = slugify(p.title)
        n = used.get(base, 0) + 1
        used[base] = n
        p.slug = base if n == 1 else f"{base}-{n}"


def unique_sidebar_labels(posts: list[Post]) -> dict[int, str]:
    """Etiquetas de barra: si el título se repite, añade un distintivo del cuerpo."""
    labels = {}
    counts: dict[tuple[str, str], list[Post]] = defaultdict(list)
    for p in posts:
        counts[(p.section_key, p.title)].append(p)
    for p in posts:
        group = counts[(p.section_key, p.title)]
        if len(group) == 1:
            labels[id(p)] = p.title
        else:
            idx = group.index(p) + 1
            labels[id(p)] = f"{p.title} ({idx})"
    return labels


def write_posts(posts: list[Post], images: list[Item]) -> None:
    # copiar imágenes
    ASSETS.mkdir(parents=True, exist_ok=True)
    for im in images:
        src = Path(im.raw)
        dest = ASSETS / im.image
        if src.exists():
            shutil.copy2(src, dest)

    # limpiar docs excepto index
    if DOCS.exists():
        for child in DOCS.iterdir():
            if child.name in ("index.mdx", "conceptos"):
                continue
            if child.is_dir():
                shutil.rmtree(child)
            else:
                child.unlink()

    labels = unique_sidebar_labels(posts)
    unique_slugs(posts)

    # índice por sección para páginas de sección
    by_sec: dict[str, list[Post]] = defaultdict(list)
    for p in posts:
        by_sec[p.section_key].append(p)

    for key, plist in by_sec.items():
        folder = SECTIONS[key][1]
        dest_dir = DOCS / folder
        dest_dir.mkdir(parents=True, exist_ok=True)

        # página índice de sección
        label, foldername = SECTIONS[key]
        intro = plist[0].description if plist and plist[0].description else ""
        lines = [
            "---",
            f"title: {yaml_str(label)}",
            f"description: {yaml_str(intro or label)}",
            "sidebar:",
            "  order: 1",
            "  label: Índice",
            "---",
            "",
        ]
        if intro:
            lines += [escape_md_text(intro), ""]
        lines.append("Publicaciones de esta sección:\n")
        for p in plist:
            if p.title in ("Anexos",) and key == "Anexos":
                continue
            lines.append(f"- [{escape_md_text(p.title)}](./{p.slug}/)")
        (dest_dir / "index.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

        for p in plist:
            if key == "Anexos" and p.title == "Anexos":
                # se escribe más abajo de forma especial (pero usamos este post)
                body = items_to_markdown(p)
                fm = [
                    "---",
                    f"title: {yaml_str('Anexos')}",
                    f"description: {yaml_str(p.description or 'Imágenes del canal sin título en el original')}",
                    "slug: anexos/imagenes",
                    "sidebar:",
                    "  order: 2",
                    "  label: Imágenes",
                    "---",
                    "",
                ]
                # Starlight slug in frontmatter might conflict with path. Better use imagenes.md
                (dest_dir / "imagenes.md").write_text("\n".join(fm).replace("slug: anexos/imagenes\n", "") + body, encoding="utf-8")
                continue
            if key == "bienvenida":
                # La bienvenida va en la portada; también una página consultable
                pass
            body = items_to_markdown(p)
            desc = first_sentence(p)
            label_s = labels[id(p)]
            # order: índice es 1, publicaciones 10+
            fm = [
                "---",
                f"title: {yaml_str(p.title)}",
                f"description: {yaml_str(desc)}",
                "sidebar:",
                f"  order: {10 + p.order}",
                f"  label: {yaml_str(label_s)}",
                "---",
                "",
            ]
            (dest_dir / f"{p.slug}.md").write_text("\n".join(fm) + body, encoding="utf-8")

    # manifiesto de extracción
    report = ROOT / "scripts" / "extraccion-reporte.txt"
    lines = [f"Publicaciones extraídas: {len(posts)}", ""]
    for p in posts:
        nimg = sum(1 for it in p.items if it.kind == "image")
        nchars = sum(len(it.raw) for it in p.items)
        lines.append(
            f"{p.section_key:28} p{p.page_start:3d}  imgs={nimg}  chars={nchars:5d}  {p.slug}  |  {p.title[:80]}"
        )
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(report.read_text())


def first_sentence(p: Post) -> str:
    for it in p.items:
        if it.kind in ("body", "list") and it.raw:
            t = re.sub(r"\s+", " ", it.raw).strip()
            return t[:160]
    return p.title[:160]


def main():
    print("Abriendo PDF…")
    doc = fitz.open(PDF)
    items, images = parse_document(doc)
    print(f"Ítems: {len(items)}  Imágenes: {len(images)}")
    posts = split_posts(items)
    # filtrar posts vacíos
    # Conservar también publicaciones que solo tienen título
    # (mensajes cortos del canal, p. ej. una disculpa).
    posts = [p for p in posts if p.items or p.title]
    # reordenar orders
    by_sec: dict[str, int] = defaultdict(int)
    for p in posts:
        by_sec[p.section_key] += 1
        p.order = by_sec[p.section_key]
    print(f"Publicaciones: {len(posts)}")
    from collections import Counter
    c = Counter(p.section_key for p in posts)
    for k, v in c.items():
        print(f"  {k}: {v}")
    write_posts(posts, images)
    print("Listo.")


if __name__ == "__main__":
    main()
