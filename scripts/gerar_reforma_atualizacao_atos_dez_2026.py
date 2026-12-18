"""Lote: reforma tributária do consumo e normas tributárias de 04 a 17/12/2026.
Especialistas: tributos_reforma_transicao, tributos_produtos, tributos_patrimonio
Documentos:
- Resolução do Senado Federal nº 61/2026 (alíquota de referência da CBS e redutor das compras públicas em 2027), texto do
  autógrafo promulgado, publicado no site do Senado (PRS 76/2026);
- Atos Conjuntos RFB/CGIBS nº 11 a 18/2026, Atos Técnicos Conjuntos nº 15 e 16/2026, Portarias Conjuntas MF/CGIBS nº 16 e
  17/2026, Ato Declaratório Interpretativo RFB nº 10/2026 e Parecer Cosit nº 23/2026 (Sijut/RFB);
- INs RFB nº 2.352 e 2.356/2026 (Sijut/RFB);
- Lei nº 15.588/2026 (CIDE-Digital), Lei Complementar nº 241/2026 (acesso da ANP às informações fiscais), Decreto nº 13.200/2026
  (prorrogação das reduções de PIS/Cofins e Cide sobre gasolina e etanol hidratado) e Lei nº 15.574/2026 (ITR e calamidade
  pública), texto original em normas.leg.br.
Uso: python3 scripts/gerar_reforma_atualizacao_atos_dez_2026.py
"""
from pathlib import Path
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import coleta_oficial as co

RFB_CGIBS = "Secretaria Especial da Receita Federal do Brasil / Comitê Gestor do Imposto sobre Bens e Serviços"
MF_CGIBS = "Ministério da Fazenda / Comitê Gestor do Imposto sobre Bens e Serviços"
RFB = "Secretaria Especial da Receita Federal do Brasil"
COSIT = "Secretaria Especial da Receita Federal do Brasil (Coordenação-Geral de Tributação - Cosit)"
SENADO = "Senado Federal"
CONGRESSO = "Congresso Nacional / Presidência da República"
PRESIDENCIA = "Presidência da República"
PDF_RSF61 = "rsf-61-2026.pdf"
ATC_ANTERIORES = "`reguladores/rfb/outros-atos/2026/ato-154934-14-2026.md`"

# (idAto, titulo, tipo, numero, data, orgao, tributos, situacao, notas, pasta)
ATOS = [
    (155072, "Ato Conjunto RFB / CGIBS nº 11, de 9 de dezembro de 2026", "Ato Conjunto", "11", "2026-12-09", RFB_CGIBS,
     ["IBS", "CBS"], "Em vigor",
     ["Procedimento para estimar o valor de mercado do bem imóvel no art. 375, § 2º, do Regulamento da CBS. O Sijut registra "
      "uma retificação (idAto 155105); o texto abaixo é o compilado."]),
    (155101, "Ato Conjunto RFB / CGIBS nº 12, de 9 de dezembro de 2026", "Ato Conjunto", "12", "2026-12-09", RFB_CGIBS,
     ["IBS", "CBS"], "Em vigor", []),
    (155113, "Ato Conjunto RFB / CGIBS nº 13, de 14 de dezembro de 2026", "Ato Conjunto", "13", "2026-12-14", RFB_CGIBS,
     ["IBS", "CBS"], "Em vigor", []),
    (155140, "Ato Conjunto RFB / CGIBS nº 14, de 14 de dezembro de 2026", "Ato Conjunto", "14", "2026-12-14", RFB_CGIBS,
     ["IBS", "CBS"], "Em vigor", []),
    (155141, "Ato Conjunto RFB / CGIBS nº 15, de 14 de dezembro de 2026", "Ato Conjunto", "15", "2026-12-14", RFB_CGIBS,
     ["IBS", "CBS"], "Em vigor", []),
    (155211, "Ato Conjunto RFB / CGIBS nº 16, de 15 de dezembro de 2026", "Ato Conjunto", "16", "2026-12-15", RFB_CGIBS,
     ["IBS", "CBS"], "Em vigor", []),
    (155212, "Ato Conjunto RFB / CGIBS nº 17, de 15 de dezembro de 2026", "Ato Conjunto", "17", "2026-12-15", RFB_CGIBS,
     ["IBS", "CBS"], "Em vigor", []),
    (155213, "Ato Conjunto RFB / CGIBS nº 18, de 15 de dezembro de 2026", "Ato Conjunto", "18", "2026-12-15", RFB_CGIBS,
     ["IBS", "CBS"], "Em vigor", []),
    (155075, "Ato Técnico Conjunto Sufis / CGIBS nº 15, de 9 de dezembro de 2026", "Ato Técnico Conjunto", "15", "2026-12-09",
     RFB_CGIBS, ["IBS", "CBS"], "Em vigor",
     ["Aprova a Nota Técnica SE/CGNFS-e nº 008, versão 1.03 (DANFSe). A NT consta do acervo em "
      "`reforma-tributaria/documentos-fiscais-eletronicos/nota-tecnica-nfse-008-v1-03-danfse.md`."]),
    (155223, "Ato Técnico Conjunto Sufis / CGIBS nº 16, de 15 de dezembro de 2026", "Ato Técnico Conjunto", "16", "2026-12-15",
     RFB_CGIBS, ["IBS", "CBS"], "Em vigor",
     ["Aprova a Nota Técnica 2025.002-RTC, versão 1.61 (NF-e e NFC-e). A NT consta do acervo em "
      "`reforma-tributaria/documentos-fiscais-eletronicos/nota-tecnica-nfe-2025-002-v1-61-leiaute-ibs-cbs-is.md`."]),
    (155226, "Portaria Conjunta MF / CGIBS nº 16, de 16 de dezembro de 2026", "Portaria Conjunta", "16", "2026-12-16",
     MF_CGIBS, ["CBS", "IBS"], "Em vigor",
     ["Percentuais de 2027 do crédito presumido nas aquisições de serviço de transporte de carga de transportador autônomo "
      "pessoa física."]),
    (155225, "Portaria Conjunta MF / CGIBS nº 17, de 17 de dezembro de 2026", "Portaria Conjunta", "17", "2026-12-17",
     MF_CGIBS, ["CBS", "IBS"], "Em vigor",
     ["Percentuais de 2027 do crédito presumido nas aquisições de bens e serviços de produtor rural ou de produtor rural "
      "integrado não contribuintes."]),
    (155151, "Ato Declaratório Interpretativo RFB nº 10, de 15 de dezembro de 2026", "Ato Declaratório Interpretativo", "10",
     "2026-12-15", RFB, ["CBS", "Simples Nacional"], "Em vigor", []),
    (155173, "Parecer Cosit nº 23, de 28 de outubro de 2026", "Parecer", "23", "2026-10-28", COSIT, ["CBS"], "Em vigor",
     ["O Sijut publicou o Parecer em 2026 com a data do ato de 28/10/2026. Trata da impossibilidade de compensação entre a CBS "
      "e os demais tributos federais e da compensação de ofício com a CBS."]),
]
# INs RFB: pasta de instruções normativas
INS = [
    (154937, "Instrução Normativa RFB nº 2.352, de 23 de novembro de 2026", "2352", "2026-11-23", ["Benefícios Fiscais"],
     ["Procedimentos de habilitação, coabilitação, concessão, reconhecimento e opção em regimes especiais de tributação, "
      "benefícios fiscais e créditos financeiros operacionalizados pela RFB."]),
    (155214, "Instrução Normativa RFB nº 2.356, de 15 de dezembro de 2026", "2356", "2026-12-15", ["IRRF", "CSLL"], []),
]
# (urn, caminho, tipo, numero, data, titulo, orgao, tema, tributos, situacao, notas)
NORMAS = [
    ("urn:lex:br:federal:lei:2026-12-15;15588",
     "federal/leis-ordinarias/lei-15588-2026-cide-digital.md", "Lei", "15588", "2026-12-15",
     "Lei nº 15.588, de 15 de dezembro de 2026 (CIDE-Digital)", CONGRESSO, "Tributário e Contábil Geral", ["CIDE"], "Em vigor",
     ["Institui a Contribuição de Intervenção no Domínio Econômico devida por agentes econômicos de grande porte da economia "
      "digital (CIDE-Digital) e trata de perdas de créditos inadimplidos (art. 6º da Lei nº 14.467/2022). O texto é o original "
      "e não foi consolidado nas leis que ela altera. A Lei foi sancionada pelo Vice-Presidente no exercício da Presidência."]),
    ("urn:lex:br:federal:lei.complementar:2026-12-07;241",
     "federal/leis-complementares/lei-complementar-241-2026-acesso-anp-dados-fiscais.md", "Lei Complementar", "241",
     "2026-12-07", "Lei Complementar nº 241, de 7 de dezembro de 2026 (Acesso da ANP às informações fiscais)", CONGRESSO,
     "Combustíveis e Energia", ["ICMS"], "Em vigor",
     ["Exige que os agentes regulados autorizem o acesso da ANP às NF-e, NFC-e e CT-e de suas operações. O sigilo fiscal "
      "(art. 198 do CTN) é tratado no próprio texto."]),
    ("urn:lex:br:federal:decreto:2026-12-09;13200",
     "federal/leis-ordinarias/combustiveis/decreto-13200-2026-prorroga-reducoes-gasolina-etanol.md", "Decreto", "13200",
     "2026-12-09", "Decreto nº 13.200, de 9 de dezembro de 2026 (Prorroga as reduções de PIS/Cofins e Cide sobre gasolina e etanol hidratado)",
     PRESIDENCIA, "Combustíveis e Energia", ["PIS/Pasep", "Cofins", "CIDE"], "Em vigor",
     ["Prorroga os prazos de redução fixados pelos Decretos nº 13.134 e nº 13.159/2026, já no acervo "
      "(`decreto-13134-2026-*.md` e `decreto-13159-2026-prorroga-reducoes-gasolina-etanol.md`)."]),
    ("urn:lex:br:federal:lei:2026-12-07;15574",
     "federal/leis-ordinarias/itr/lei-15574-2026-itr-area-utilizada-calamidade.md", "Lei", "15574", "2026-12-07",
     "Lei nº 15.574, de 7 de dezembro de 2026 (ITR: área utilizada em calamidade pública)", CONGRESSO,
     "Patrimônio, Herança e Veículos", ["ITR"], "Em vigor",
     ["Altera a Lei nº 9.393/1996 (`federal/regulamentos/itr/lei-9393-1996-lei-do-itr.md`) para considerar efetivamente utilizada "
      "a área de imóvel rural em área de calamidade pública com frustração de safras ou destruição de pastagens. O texto é o "
      "original, sem consolidação na Lei nº 9.393/1996."]),
]


def caminho_ato(id_ato: int, numero: str, data: str) -> str:
    return f"reguladores/rfb/outros-atos/{data[:4]}/ato-{id_ato}-{numero}-{data[:4]}.md"


def caminho_in(id_ato: int, numero: str, data: str) -> str:
    return f"reguladores/rfb/instrucoes-normativas/{data[:4]}/ato-{id_ato}-{numero}-{data[:4]}.md"


def limpar_ementa(doc: str, ementa: str) -> str:
    """Substitui a ementa do frontmatter por um texto curto (o Sijut traz a ementa do Parecer com o cabeçalho)."""
    return re.sub(r'^ementa: ".*"$', 'ementa: "' + ementa.replace('"', "'") + '"', doc, count=1, flags=re.M)


def resolucao_senado_61() -> str:
    pdf = co.CACHE_PDF / PDF_RSF61
    if not pdf.exists():
        raise RuntimeError(f"Autógrafo da RSF 61/2026 ausente em {pdf} (baixar do PRS 76/2026, site do Senado)")
    import pdf_regulamento as pdfr
    texto = "\n".join(re.sub(r"\s+", " ", l).strip() for l in pdfr.pdftotext(pdf).split("\n"))
    corpo_md = "\n".join([
        "RESOLUÇÃO Nº 61, DE 2026",
        "Fixa a alíquota de referência da Contribuição Social sobre Bens e Serviços (CBS) e o redutor a ser aplicado sobre as "
        "alíquotas da CBS nas operações contratadas pela administração pública direta, por autarquias e por fundações públicas, "
        "inclusive suas importações, para o exercício de 2027.",
        "O Senado Federal resolve:",
        "Art. 1º A alíquota de referência da Contribuição Social sobre Bens e Serviços (CBS) é de 10,5% (dez inteiros e cinco "
        "décimos por cento) para o exercício de 2027.",
        "Art. 2º O redutor a ser aplicado sobre as alíquotas da CBS nas operações contratadas pela administração pública direta, "
        "por autarquias e por fundações públicas, inclusive suas importações, é de 39,7% (trinta e nove inteiros e sete décimos "
        "por cento) para o exercício de 2027, observadas as exceções previstas no parágrafo único do art. 472 da Lei "
        "Complementar nº 214, de 16 de janeiro de 2025.",
        "Art. 3º Esta Resolução entra em vigor na data de sua publicação.",
        "Brasília, na data da assinatura.",
        "Senador Davi Alcolumbre",
        "Presidente do Senado Federal",
    ])
    # confere que o texto do autógrafo contém os mesmos números do corpo montado
    for exigido in ("10,5%", "39,7%", "parágrafo único do art. 472"):
        if exigido.replace(" ", "") not in re.sub(r"\s+", "", texto):
            raise RuntimeError(f"O autógrafo não traz {exigido!r}")
    urn = "urn:lex:br:senado.federal:resolucao:2026-12-10;61"
    meta = {
        "titulo": "Resolução do Senado Federal nº 61, de 10 de dezembro de 2026 (Alíquota de referência da CBS e redutor das compras públicas em 2027)",
        "esfera": "Federal", "orgao": SENADO, "tipo": "Resolução", "numero": "61", "data": "2026-12-10", "ano": "2026",
        "tema_tributario": "Reforma Tributária e Transição", "tributos_afetados": ["CBS"], "situacao": "Em vigor",
        "revogada": False, "fonte": co.url_normas_leg(urn),
        "ementa": "Fixa a alíquota de referência da Contribuição Social sobre Bens e Serviços (CBS) e o redutor a ser aplicado sobre as "
                  "alíquotas da CBS nas operações contratadas pela administração pública direta, por autarquias e por fundações "
                  "públicas, inclusive suas importações, para o exercício de 2027.",
    }
    notas = [
        "Texto do autógrafo da Resolução, assinado eletronicamente pelo Presidente do Senado em 10/12/2026 e anexado à matéria "
        f"PRS 76/2026 no site do Senado Federal, consultado em {co.DATA_CONSULTA_BR}. Publicada no Diário Oficial da União de "
        "11/12/2026, seção 1, página 4. A página de normas.leg.br não devolve o texto, por isso a fonte é a ficha da norma e o "
        "texto vem do autógrafo.",
        "Resultado do Projeto de Resolução do Senado nº 76/2026, aprovado pelo Plenário em 09/12/2026. A alíquota de 10,5% é menor "
        "que os 11,3% calculados pelo TCU (`reforma-tributaria/publicacoes/2026/tcu-calculo-referencia-cbs-2027.md`), e o redutor "
        "de 39,7% é menor que os 44,2% do cálculo do TCU. Fundamento: Lei Complementar nº 214/2025 "
        "(`reforma-tributaria/lei-complementar-214-2025.md`).",
    ]
    extras = {"data_consulta": co.DATA_CONSULTA, "versao_texto": "Autógrafo (Senado Federal, 10/12/2026)"}
    return co.montar_documento(meta, corpo_md, notas, extras)


if __name__ == "__main__":
    destino = co.gravar("reforma-tributaria/resolucao-senado-61-2026-aliquota-referencia-cbs-2027.md", resolucao_senado_61())
    print(f"[Reforma dez/2026 B] {destino.relative_to(co.RAIZ)} ({destino.stat().st_size} bytes)")
    for id_ato, titulo, tipo, numero, data, orgao, tributos, situacao, notas in ATOS:
        doc, _ = co.documento_sijut(id_ato, titulo, tipo, numero, data, orgao, tributos, notas_extra=notas, situacao=situacao)
        if tipo == "Parecer":
            doc = limpar_ementa(doc, "Extinção de débitos e utilização de créditos da CBS: impossibilidade de compensação entre CBS e demais tributos federais e de compensação de ofício com CBS.")
        destino = co.gravar(caminho_ato(id_ato, numero, data), doc)
        print(f"[Reforma dez/2026 B] {destino.relative_to(co.RAIZ)} ({destino.stat().st_size} bytes)")
    for id_ato, titulo, numero, data, tributos, notas in INS:
        doc, _ = co.documento_sijut(id_ato, titulo, "Instrução Normativa", numero, data, RFB, tributos,
                                    tema="Processo Tributário e Fiscal", notas_extra=notas)
        destino = co.gravar(caminho_in(id_ato, numero, data), doc)
        print(f"[Reforma dez/2026 B] {destino.relative_to(co.RAIZ)} ({destino.stat().st_size} bytes)")
    for urn, caminho, tipo, numero, data, titulo, orgao, tema, tributos, situacao, notas in NORMAS:
        doc = co.documento_lexml(urn, tipo, numero, data, titulo, orgao, tema, tributos, situacao, notas)
        destino = co.gravar(caminho, doc)
        print(f"[Reforma dez/2026 B] {destino.relative_to(co.RAIZ)} ({destino.stat().st_size} bytes)")
