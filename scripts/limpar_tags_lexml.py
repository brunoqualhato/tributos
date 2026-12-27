"""Remove marcadores brutos de controle LexML (ex: ###LEI-005172-251066@@@) dos arquivos."""
from pathlib import Path
import re
import sys

SCRIPT_DIR = Path(__file__).resolve().parent
RAIZ = SCRIPT_DIR.parent
sys.path.insert(0, str(SCRIPT_DIR))
from comum import listar_documentos_acervo

padrao_tag = re.compile(r'###[A-Z0-9_-]+@@@')

corrigidos = 0
for p in listar_documentos_acervo(RAIZ):
    content = p.read_text(encoding="utf-8")
    if padrao_tag.search(content):
        novo_content = padrao_tag.sub("", content)
        # Limpar quebras de linha duplas desnecessárias deixadas pelas tags
        novo_content = re.sub(r'\n{3,}', '\n\n', novo_content)
        p.write_text(novo_content, encoding="utf-8")
        corrigidos += 1
        print(f"[TAG LEXML LIMPA] {p.relative_to(RAIZ)}")

print(f"\nTotal de arquivos limpos: {corrigidos}")
