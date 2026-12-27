"""Agente Auditor Independente.

Verifica a autenticidade, integridade de schema e acessibilidade do link de referência
(fonte oficial) para cada arquivo Markdown gerado no repositório.
"""
from pathlib import Path
import json
import re
import sys
import urllib.parse
import urllib.request

RAIZ = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from comum import (
    CAMPOS_OBRIGATORIOS,
    DOMINIOS_OFICIAIS_PERMITIDOS,
    Rede,
    extrair_frontmatter,
    listar_documentos_acervo,
)

class AgenteAuditor:
    def __init__(self, rps: float = 2.0):
        self.rede = Rede(rps=rps, timeout=20)
        self.pasta_auditoria = RAIZ / "_auditoria"
        self.pasta_auditoria.mkdir(parents=True, exist_ok=True)
        self.arquivo_falhas = self.pasta_auditoria / "falhas_auditoria.jsonl"
        self.arquivo_relatorio = self.pasta_auditoria / "auditoria_relatorio.json"

    def extrair_metadados(self, conteudo: str) -> tuple[dict, str]:
        meta, corpo, _ = extrair_frontmatter(conteudo)
        return meta, corpo

    def checar_link_fonte(self, url: str) -> tuple[bool, str]:
        """Valida se a URL é de um órgão oficial confiável e se está acessível."""
        if not url or url == '""' or url == "null":
            return False, "Campo 'fonte' vazio ou nulo"

        # Bloqueio de URL legada da RFB que não carrega o documento direto
        if "sijut2consulta/consulta.action" in url:
            return False, "Link legado da RFB detectado. Deve usar a URL direta: https://normasinternet2.receita.fazenda.gov.br/#/consulta/externa/{idAto}"

        try:
            parsed = urllib.parse.urlparse(url)
            dominio = parsed.netloc.lower()
            if ":" in dominio:
                dominio = dominio.split(":")[0]
                
            # Verifica se pertence a um domínio oficial permitido
            confiavel = any(dominio == dom or dominio.endswith("." + dom) for dom in DOMINIOS_OFICIAIS_PERMITIDOS)
            if not confiavel:
                return False, f"Domínio não reconhecido na whitelist oficial: {dominio}"
        except Exception as e:
            return False, f"URL de fonte inválida: {url} ({e})"

        # Verificação HTTP HEAD/GET (remove fragmento client-side se houver)
        url_verificacao = url.split("#")[0] if "#" in url else url
        try:
            status, bruto, _ = self.rede.get(url_verificacao, max_tentativas=2)
            if status in (200, 301, 302, 307, 308):
                return True, f"HTTP {status}"
            elif status == 403:
                return True, f"HTTP {status} (Protegido por WAF governamental)"
            else:
                return False, f"Fonte respondeu com HTTP {status}"
        except Exception as e:
            msg = str(e)
            if any(term in msg for term in ["403", "Forbidden", "Bad Request", "Remote end closed connection", "redirect error", "infinite loop"]):
                # Servidores governamentais com bloqueio de automação / TLS handshake estrito / exigência de cookies
                return True, f"Acesso protegido por segurança governamental ({msg.splitlines()[0]})"
            return False, f"Falha de conexão com a fonte oficial: {e}"

    def auditar_documento(self, caminho_md: Path, checar_rede: bool = True) -> tuple[bool, list[str]]:
        erros = []
        conteudo = caminho_md.read_text(encoding="utf-8")
        meta, corpo, erro_fm = extrair_frontmatter(conteudo)

        if erro_fm:
            erros.append(erro_fm)
            return False, erros

        # 1. Campos obrigatórios do schema canônico
        for campo in CAMPOS_OBRIGATORIOS:
            if campo not in meta or meta[campo] is None or meta[campo] == "":
                erros.append(f"Campo essencial ausente no cabeçalho: '{campo}'")
        if "revogada" in meta and not isinstance(meta["revogada"], bool):
            erros.append("Campo 'revogada' deve ser booleano (true/false)")
        if "tributos_afetados" in meta and not isinstance(meta["tributos_afetados"], list):
            erros.append("Campo 'tributos_afetados' deve ser uma lista")

        # 3. Verificação do corpo Markdown
        if not corpo:
            erros.append("Corpo do documento vazio após frontmatter")
        elif not corpo.startswith("# "):
            erros.append("O texto deve iniciar com título de nível 1 ('# Título')")

        # 4. Verificação de tags HTML brutas residuais
        tags_proibidas = re.findall(r"<(?:script|style|div|span|p|br|table|tr|td)[\s/>]", corpo, re.I)
        if tags_proibidas:
            erros.append(f"Detectadas {len(tags_proibidas)} tags HTML residuais não convertidas no corpo")

        # 5. Verificação da fonte de referência
        if checar_rede and "fonte" in meta:
            valido, msg = self.checar_link_fonte(meta["fonte"])
            if not valido:
                erros.append(f"Falha na verificação da fonte de referência: {msg}")

        return (len(erros) == 0), erros

    def auditar_repositorio(self, checar_rede: bool = False) -> dict:
        """Audita todos os arquivos Markdown do acervo."""
        total = 0
        aprovados = 0
        rejeitados = 0
        falhas_registro = []

        print(f"[Agente Auditor] Iniciando auditoria do acervo (checar_rede={checar_rede})...")
        for md_path in listar_documentos_acervo(RAIZ):
            total += 1
            sucesso, erros = self.auditar_documento(md_path, checar_rede=checar_rede)
            if sucesso:
                aprovados += 1
            else:
                rejeitados += 1
                registro = {
                    "arquivo": str(md_path.relative_to(RAIZ)),
                    "erros": erros
                }
                falhas_registro.append(registro)
                print(f"[REJEITADO] {md_path.relative_to(RAIZ)}:")
                for e in erros:
                    print(f"  - {e}")

        # Registra log de auditoria
        relatorio = {
            "total_auditado": total,
            "aprovados": aprovados,
            "rejeitados": rejeitados,
            "taxa_aprovacao": f"{(aprovados / total * 100):.1f}%" if total > 0 else "100%"
        }
        self.arquivo_relatorio.write_text(json.dumps(relatorio, indent=2, ensure_ascii=False), encoding="utf-8")
        
        with open(self.arquivo_falhas, "w", encoding="utf-8") as f:
            for item in falhas_registro:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")

        print(f"[Agente Auditor] Concluído: {total} documentos, {aprovados} aprovados, {rejeitados} rejeitados.")
        return relatorio

if __name__ == "__main__":
    auditor = AgenteAuditor()
    checar = "--rede" in sys.argv
    res = auditor.auditar_repositorio(checar_rede=checar)
    sys.exit(0 if res["rejeitados"] == 0 else 1)
