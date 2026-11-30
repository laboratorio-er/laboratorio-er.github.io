"""Compara el cuerpo (sin frontmatter) de cada publicación .md con el commit indicado (por defecto HEAD)."""
import subprocess, sys
from pathlib import Path
ref = sys.argv[1] if len(sys.argv) > 1 else 'HEAD'
root = Path(__file__).resolve().parent.parent
def body(t):
    if not t.startswith('---\n'): return t
    return t[t.index('\n---\n', 3) + 5:]
files = subprocess.run(['git', 'ls-tree', '-r', '--name-only', ref, 'src/content/docs'], cwd=root, capture_output=True, text=True).stdout.split()
ok = bad = 0
for f in files:
    if not f.endswith('.md'):
        continue
    old = subprocess.run(['git', 'show', f'{ref}:{f}'], cwd=root, capture_output=True, text=True).stdout
    p = root / f
    if not p.exists():
        print('ELIMINADO', f); bad += 1; continue
    if body(old) == body(p.read_text()):
        ok += 1
    else:
        print('CAMBIÓ', f); bad += 1
print(f'cuerpos idénticos: {ok}, distintos: {bad}')
sys.exit(1 if bad else 0)
