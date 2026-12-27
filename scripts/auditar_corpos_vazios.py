"""Lista documentos do acervo com corpo vazio ou muito curto."""
from pathlib import Path
import sys

SCRIPT_DIR = Path(__file__).resolve().parent
RAIZ = SCRIPT_DIR.parent
sys.path.insert(0, str(SCRIPT_DIR))
from comum import extrair_frontmatter, listar_documentos_acervo

docs = listar_documentos_acervo(RAIZ)
empty_bodies = []
tiny_bodies = []

for p in docs:
    _, corpo, erro_fm = extrair_frontmatter(p.read_text(encoding="utf-8", errors="replace"))
    if erro_fm:
        empty_bodies.append((str(p.relative_to(RAIZ)), erro_fm))
        continue
    body_lines = [l for l in corpo.splitlines() if l.strip() and not l.startswith("# ")]
    body_text = "\n".join(body_lines).strip()
    if len(body_text) == 0:
        empty_bodies.append((str(p.relative_to(RAIZ)), "Corpo completamente vazio"))
    elif len(body_lines) < 3 or len(body_text) < 50:
        tiny_bodies.append((str(p.relative_to(RAIZ)), len(body_lines), len(body_text)))

print(f"Total documentos analisados: {len(docs)}")
print(f"Documentos com corpo vazio: {len(empty_bodies)}")
for item in empty_bodies:
    print(f"  {item[0]}: {item[1]}")

print(f"\nDocumentos com corpo minusculo (<3 linhas úteis ou <50 chars): {len(tiny_bodies)}")
for item in tiny_bodies[:30]:
    print(f"  {item[0]} ({item[1]} linhas, {item[2]} chars)")
