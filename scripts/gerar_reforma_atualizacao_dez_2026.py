"""Lote: atualização da Reforma Tributária do Consumo, 28/11 a 10/12/2026.
Especialista: tributos_reforma_transicao
Documentos:
- Decreto nº 13.194/2026 (altera o Regulamento da CBS), texto original (normas.leg.br);
- Resolução CGIBS nº 23/2026 (altera o Regulamento do IBS), PDF oficial do CGIBS;
- Ato Conjunto RFB/CGIBS nº 9/2026 (PNCT em 2027) e nº 10/2026 (RTS, postergação do pagamento), Sijut/RFB;
- Portaria MF nº 3.543/2026 (substitui o Anexo da Portaria MF nº 3.074/2026), Sijut/RFB;
- Atos Técnicos Conjuntos nº 13 e nº 14/2026, Sijut/RFB.
Uso: python3 scripts/gerar_reforma_atualizacao_dez_2026.py
"""
from pathlib import Path
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import coleta_oficial as co
import pdf_regulamento as pdfr
from gerar_reforma_regulamentos_2026 import RX_TITULO_RES, ORGAO_CGIBS

CGIBS = "https://www.cgibs.gov.br/upload/arquivos"
PDF_RES23 = f"{CGIBS}/202612/02165956-resolucao-cgibs-n-23-2026.pdf"
RFB_CGIBS = "Secretaria Especial da Receita Federal do Brasil / Comitê Gestor do Imposto sobre Bens e Serviços"
MF = "Ministério da Fazenda"


def decreto_13194() -> str:
    urn = "urn:lex:br:federal:decreto:2026-12-02;13194"
    meta = {
        "titulo": "Decreto nº 13.194, de 2 de dezembro de 2026 (Altera o Regulamento da CBS)",
        "esfera": "Federal", "orgao": "Presidência da República", "tipo": "Decreto", "numero": "13194",
        "data": "2026-12-02", "ano": "2026", "tema_tributario": "Reforma Tributária e Transição",
        "tributos_afetados": ["CBS", "IBS"], "situacao": "Em vigor", "revogada": False,
        "fonte": co.url_normas_leg(urn),
        "ementa": "Altera o Decreto nº 12.955, de 29 de abril de 2026, que regulamenta a Contribuição Social sobre Bens e Serviços - CBS.",
    }
    notas = [
        "Texto original obtido em normas.leg.br em " f"{co.DATA_CONSULTA_BR}. Altera o Regulamento da CBS "
        "(`decreto-12955-2026-regulamento-cbs.md`) em brindes, doações e CBS antecipada, substituição de documentos "
        "fiscais emitidos com erro, eventos da DeRE, serviços financeiros, produtor rural, mercado imobiliário, "
        "cooperativas, Zona Franca de Manaus, regime automotivo e créditos de estoque de abertura. O texto espelhado "
        "para o IBS está na Resolução CGIBS nº 23/2026 (`resolucao-cgibs-23-2026-altera-regulamento-ibs.md`).",
    ]
    extras = {"data_consulta": co.DATA_CONSULTA, "versao_texto": "Original (DOU de 02/12/2026)"}
    return co.montar_documento(meta, co.lexml_para_md(urn), notas, extras)


def resolucao_cgibs_23() -> str:
    pdf = co.baixar_pdf(PDF_RES23, "resolucao-cgibs-23-2026.pdf")
    corpo = pdfr.corpo_para_markdown(pdfr.pdftotext(pdf), RX_TITULO_RES)
    meta = {
        "titulo": "Resolução CGIBS nº 23, de 2 de dezembro de 2026 (Altera o Regulamento do IBS)",
        "esfera": "Federal", "orgao": ORGAO_CGIBS, "tipo": "Resolução", "numero": "23",
        "data": "2026-12-02", "ano": "2026", "tema_tributario": "Reforma Tributária e Transição",
        "tributos_afetados": ["IBS", "CBS"], "situacao": "Em vigor", "revogada": False,
        "fonte": PDF_RES23,
        "ementa": "Altera a Resolução CGIBS nº 6, de 30 de abril de 2026, que regulamenta o Imposto sobre Bens e Serviços (IBS) e dá outras providências.",
    }
    notas = [
        "Texto extraído do PDF oficial divulgado no portal do CGIBS em 02/12/2026, consultado em "
        f"{co.DATA_CONSULTA_BR}. Altera o Regulamento do IBS (`resolucao-cgibs-6-2026-regulamento-ibs.md`) em "
        "correspondência com o Decreto nº 13.194/2026 (`decreto-13194-2026-altera-regulamento-cbs.md`). "
        "Sinais gráficos como travessões podem diferir do original; em caso de dúvida, prevalece o PDF.",
    ]
    extras = {"data_consulta": co.DATA_CONSULTA, "versao_texto": "Original (portal do CGIBS, 02/12/2026)"}
    return co.montar_documento(meta, corpo, notas, extras)


# (idAto, titulo, tipo, numero, data, orgao, tributos, situacao, notas)
ATOS = [
    (154826, "Ato Conjunto RFB / CGIBS nº 9, de 1º de dezembro de 2026", "Ato Conjunto", "9", "2026-12-01",
     RFB_CGIBS, ["IBS", "CBS"], "Em vigor (efeitos até 31/12/2027)",
     ["Regulamenta o Programa Nacional de Conformidade Tributária (PNCT) para 2027. O PNCT de 2026 consta do "
      "Ato Conjunto RFB/CGIBS nº 5/2026 (`ato-152862-5-2026.md`)."]),
    (155001, "Ato Conjunto RFB / CGIBS nº 10, de 4 de dezembro de 2026", "Ato Conjunto", "10", "2026-12-04",
     RFB_CGIBS, ["IBS", "CBS"], "Em vigor", []),
    (154804, "Portaria MF nº 3.543, de 30 de novembro de 2026", "Portaria", "3543", "2026-11-30",
     MF, ["CBS"], "Em vigor",
     ["Substitui o Anexo da Portaria MF nº 3.074/2026 (`ato-154060-3074-2026.md`), que traz as alíquotas da CBS "
      "sobre combustíveis; o Anexo vigente é o desta Portaria."]),
    (154819, "Ato Técnico Conjunto Sufis / CGIBS nº 13, de 30 de novembro de 2026", "Ato Técnico Conjunto", "13",
     "2026-11-30", RFB_CGIBS, ["IBS", "CBS"], "Em vigor",
     ["Aprova a documentação técnica dos documentos fiscais eletrônicos que especifica. As Notas Técnicas citadas ficam "
      "nos portais indicados no texto e não integram o acervo."]),
    (154934, "Ato Técnico Conjunto Sufis / CGIBS nº 14, de 3 de dezembro de 2026", "Ato Técnico Conjunto", "14",
     "2026-12-03", RFB_CGIBS, ["IBS", "CBS"], "Em vigor",
     ["Aprova a documentação técnica dos documentos fiscais que especifica. As Notas Técnicas citadas ficam nos "
      "portais indicados no texto e não integram o acervo."]),
]


def caminho_ato(id_ato: int, numero: str, data: str) -> str:
    ano = data[:4]
    return f"reguladores/rfb/outros-atos/{ano}/ato-{id_ato}-{numero}-{ano}.md"


if __name__ == "__main__":
    for caminho, construtor in [
        ("reforma-tributaria/regulamentos/decreto-13194-2026-altera-regulamento-cbs.md", decreto_13194),
        ("reforma-tributaria/regulamentos/resolucao-cgibs-23-2026-altera-regulamento-ibs.md", resolucao_cgibs_23),
    ]:
        destino = co.gravar(caminho, construtor())
        print(f"[Reforma dez/2026] {destino.relative_to(co.RAIZ)} ({destino.stat().st_size} bytes)")
    for id_ato, titulo, tipo, numero, data, orgao, tributos, situacao, notas in ATOS:
        doc, _ = co.documento_sijut(id_ato, titulo, tipo, numero, data, orgao, tributos,
                                    notas_extra=notas, situacao=situacao)
        destino = co.gravar(caminho_ato(id_ato, numero, data), doc)
        print(f"[Reforma dez/2026] {destino.relative_to(co.RAIZ)} ({destino.stat().st_size} bytes)")
