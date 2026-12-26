"""Lote: reforma tributária e normas tributárias de 18 a 24/12/2026 (segunda rodada de dezembro).
Especialistas: tributos_reforma_transicao, tributos_simples, tributos_dividendos
Documentos:
- Lei Complementar nº 242/2026 (PDP, fomento cultural, transporte aéreo, resíduos sólidos, FIFA 2027 e LC 224/2025),
  texto original em normas.leg.br;
- Atos Conjuntos RFB/CGIBS nº 19 a 27/2026, Ato Técnico Conjunto Suara/CGIBS nº 17/2026, Resolução CGSN nº 199/2026,
  Portaria Conjunta STN/RFB nº 18/2026 e Ato Declaratório Interpretativo RFB nº 9/2026 (Sijut/RFB).
Uso: python3 scripts/gerar_reforma_dez_2026_rodada2.py
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import coleta_oficial as co

RFB_CGIBS = "Secretaria Especial da Receita Federal do Brasil / Comitê Gestor do Imposto sobre Bens e Serviços"
STN_RFB = "Secretaria do Tesouro Nacional / Secretaria Especial da Receita Federal do Brasil"
RFB = "Secretaria Especial da Receita Federal do Brasil"
CGSN = "Comitê Gestor do Simples Nacional (CGSN)"
CONGRESSO = "Congresso Nacional / Presidência da República"

# (idAto, titulo, tipo, numero, data, orgao, tributos, situacao, notas, tema)
ATOS = [
    (155228, "Ato Declaratório Interpretativo RFB nº 9, de 10 de dezembro de 2026", "Ato Declaratório Interpretativo", "9",
     "2026-12-10", RFB, ["CBS", "Imposto Seletivo"], "Em vigor",
     ["Mantém eficazes, a partir de 1º de janeiro de 2027, os atos de habilitação, coabilitação e autorização expedidos com "
      "fundamento na legislação do PIS/Pasep, da Cofins e do IPI para fins dos benefícios fiscais e regimes especiais de "
      "tributação disciplinados na legislação da CBS e do Imposto Seletivo."], "Reforma Tributária e Transição"),
    (155256, "Ato Técnico Conjunto Suara / CGIBS nº 17, de 17 de dezembro de 2026", "Ato Técnico Conjunto", "17",
     "2026-12-17", RFB_CGIBS, ["IBS", "CBS", "Split Payment"], "Em vigor",
     ["Aprova a documentação técnica da Plataforma Pública do Split Payment: Guia Introdutório (versão 1.0.0), Manual de "
      "Integração (1.2.0), Documento OpenAPI (1.2.0), Manual de Operações (1.1.0), Manual de Segurança (1.1.0) e Manual de "
      "Tempos (1.1.0), a serem disponibilizados em https://consumo.tributos.gov.br e https://www.cgibs.gov.br. A "
      "documentação técnica em si não integra o acervo."], "Reforma Tributária e Transição"),
    (155314, "Resolução CGSN nº 199, de 18 de dezembro de 2026", "Resolução", "199", "2026-12-18", CGSN,
     ["Simples Nacional", "IBS", "CBS"], "Em vigor",
     ["Altera as Resoluções CGSN nº 140/2018 (`federal/leis-complementares/simples/resolucao-cgsn-140-2018-simples-nacional.md`) "
      "e nº 196/2026 (`reguladores/rfb/outros-atos/2026/ato-154694-196-2026.md`)."], "Reforma Tributária e Transição"),
    (155339, "Portaria Conjunta STN / RFB nº 18, de 21 de dezembro de 2026", "Portaria Conjunta", "18", "2026-12-21",
     STN_RFB, ["IBS", "CBS"], "Em vigor",
     ["Estabelece procedimentos técnicos e operacionais para a pré-autorização de pagamentos no Siafi no âmbito da reforma "
      "tributária do consumo, com fundamento no art. 114 da Lei Complementar nº 214/2025 e nos arts. 489, 491 e 494 do "
      "Decreto nº 12.955/2026."], "Reforma Tributária e Transição"),
    (155278, "Ato Conjunto RFB / CGIBS nº 19, de 18 de dezembro de 2026", "Ato Conjunto", "19", "2026-12-18",
     RFB_CGIBS, ["IBS", "CBS"], "Em vigor",
     ["Especifica impostos, taxas, contribuições e direitos que integram a base de cálculo da CBS e do IBS na importação de "
      "bens materiais (arts. 80, caput, inciso XIII, do Decreto nº 12.955/2026 e da Resolução CGIBS nº 6/2026). Aprovado na "
      "23ª Reunião Extraordinária do Conselho Superior do CGIBS, em 15/12/2026."], "Reforma Tributária e Transição"),
    (155276, "Ato Conjunto RFB / CGIBS nº 20, de 18 de dezembro de 2026", "Ato Conjunto", "20", "2026-12-18",
     RFB_CGIBS, ["IBS", "CBS"], "Em vigor",
     ["Disciplina a alocação de créditos de CBS e IBS na incorporação imobiliária e no parcelamento do solo e veda a "
      "apropriação de créditos relativos às contrapartidas que integram o redutor de ajuste (arts. 365, 375, 380, 389 e 390 "
      "do Decreto nº 12.955/2026 e da Resolução CGIBS nº 6/2026)."], "Reforma Tributária e Transição"),
    (155279, "Ato Conjunto RFB / CGIBS nº 21, de 18 de dezembro de 2026", "Ato Conjunto", "21", "2026-12-18",
     RFB_CGIBS, ["IBS", "CBS"], "Em vigor",
     ["Disciplina o recálculo de CBS e IBS nas alienações de unidades imobiliárias resultantes de incorporação imobiliária ou "
      "parcelamento do solo quando utilizado valor estimado no redutor de ajuste no início das vendas (arts. 375 e 375-A do "
      "Decreto nº 12.955/2026 e da Resolução CGIBS nº 6/2026)."], "Reforma Tributária e Transição"),
    (155274, "Ato Conjunto RFB / CGIBS nº 22, de 18 de dezembro de 2026", "Ato Conjunto", "22", "2026-12-18",
     RFB_CGIBS, ["IBS", "CBS"], "Em vigor",
     ["Disciplina o laudo de avaliação da deficiência e da condição de pessoa com transtorno do espectro autista e o "
      "reconhecimento do direito às reduções a zero das alíquotas de CBS e IBS na aquisição de automóveis (arts. 227, § 1º, "
      "e 229 do Decreto nº 12.955/2026 e da Resolução CGIBS nº 6/2026)."], "Reforma Tributária e Transição"),
    (155277, "Ato Conjunto RFB / CGIBS nº 23, de 18 de dezembro de 2026", "Ato Conjunto", "23", "2026-12-18",
     RFB_CGIBS, ["IBS", "CBS"], "Em vigor",
     ["Estabelece critérios para a base de cálculo de CBS e IBS nas operações de seguros de ramos elementares e de pessoas "
      "sem cobertura por sobrevivência (art. 319, § 5º, inciso I, do Decreto nº 12.955/2026 e da Resolução CGIBS nº 6/2026)."],
     "Reforma Tributária e Transição"),
    (155341, "Ato Conjunto RFB / CGIBS nº 24, de 22 de dezembro de 2026", "Ato Conjunto", "24", "2026-12-22",
     RFB_CGIBS, ["IBS", "CBS"], "Em vigor",
     ["Estabelece procedimentos de habilitação e de cancelamento para a suspensão do pagamento de CBS e IBS no fornecimento "
      "de bens materiais com o fim específico de exportação a empresa comercial exportadora e no fornecimento de produtos "
      "agropecuários in natura para contribuinte do regime regular que promova industrialização destinada à exportação (art. "
      "100 do Decreto nº 12.955/2026 e da Resolução CGIBS nº 6/2026)."], "Reforma Tributária e Transição"),
    (155344, "Ato Conjunto RFB / CGIBS nº 25, de 22 de dezembro de 2026", "Ato Conjunto", "25", "2026-12-22",
     RFB_CGIBS, ["IBS", "CBS"], "Em vigor",
     ["Fixa limites percentuais mínimos e máximos e parâmetros aplicáveis sobre o valor de referência do bem imóvel para "
      "determinação do valor de mercado como base de cálculo de CBS e IBS nas operações não onerosas ou a valor inferior ao "
      "de mercado de locação, cessão, arrendamento e constituição, transmissão ou cessão de direitos reais sobre bens imóveis "
      "(art. 364, § 8º, incisos II, 'b', e III, 'b', do Decreto nº 12.955/2026 e da Resolução CGIBS nº 6/2026)."],
     "Reforma Tributária e Transição"),
    (155342, "Ato Conjunto RFB / CGIBS nº 26, de 22 de dezembro de 2026", "Ato Conjunto", "26", "2026-12-22",
     RFB_CGIBS, ["IBS", "CBS"], "Em vigor",
     ["Dispõe sobre hipóteses, critérios e condições de suspensão de CBS e IBS nas operações com hidrocarbonetos líquidos "
      "derivados de petróleo não combustíveis ou de gás natural, inclusive nafta, adquiridos por centrais petroquímicas como "
      "insumo pela indústria petroquímica (arts. 259, §§ 2º e 3º, do Decreto nº 12.955/2026 e da Resolução CGIBS nº 6/2026)."],
     "Reforma Tributária e Transição"),
    (155343, "Ato Conjunto RFB / CGIBS nº 27, de 22 de dezembro de 2026", "Ato Conjunto", "27", "2026-12-22",
     RFB_CGIBS, ["IBS", "CBS"], "Em vigor",
     ["Altera o Ato Conjunto RFB/CGIBS nº 4/2026 (`reguladores/rfb/outros-atos/2026/ato-152616-4-2026.md`), que fixa as "
      "datas de obrigatoriedade de emissão dos documentos fiscais eletrônicos (art. 112 do Decreto nº 12.955/2026 e da "
      "Resolução CGIBS nº 6/2026)."], "Reforma Tributária e Transição"),
]

# (urn, caminho, tipo, numero, data, titulo, orgao, tema, tributos, situacao, notas)
NORMAS = [
    ("urn:lex:br:federal:lei.complementar:2026-12-18;242",
     "federal/leis-complementares/lei-complementar-242-2026-pdp-cultura-transporte-aereo-residuos-solidos.md",
     "Lei Complementar", "242", "2026-12-18",
     "Lei Complementar nº 242, de 18 de dezembro de 2026 (PDP, fomento cultural, transporte aéreo, resíduos sólidos, FIFA 2027 e LC 224/2025)",
     CONGRESSO, "Reforma Tributária e Transição", ["IRPJ", "CSLL", "IRPF", "IBS", "CBS", "Imposto Seletivo"], "Em vigor",
     ["Altera a Lei Complementar nº 214/2025 (`reforma-tributaria/lei-complementar-214-2025.md`) e exclui incentivos à "
      "cultura e ao esporte da redução prevista no art. 4º da Lei Complementar nº 224/2025 "
      "(`federal/beneficios-tributarios/lei-complementar-224-2025-reducao-beneficios-tributarios.md`). Trata também das "
      "receitas de PDP no SUS, dos recursos de fomento cultural, do regime do transporte aéreo, do crédito presumido e do "
      "diferimento de IBS e CBS na cadeia de resíduos sólidos e da CBS nas operações das entidades beneficiárias da Copa do "
      "Mundo Feminina FIFA 2027. O texto é o original, sem consolidação nas leis alteradas."]),
]


def caminho_ato(id_ato: int, numero: str, data: str) -> str:
    return f"reguladores/rfb/outros-atos/{data[:4]}/ato-{id_ato}-{numero}-{data[:4]}.md"


if __name__ == "__main__":
    for id_ato, titulo, tipo, numero, data, orgao, tributos, situacao, notas, tema in ATOS:
        doc, _ = co.documento_sijut(id_ato, titulo, tipo, numero, data, orgao, tributos, tema=tema,
                                    notas_extra=notas, situacao=situacao)
        destino = co.gravar(caminho_ato(id_ato, numero, data), doc)
        print(f"[Reforma dez/2026 rodada 2] {destino.relative_to(co.RAIZ)} ({destino.stat().st_size} bytes)")
    for urn, caminho, tipo, numero, data, titulo, orgao, tema, tributos, situacao, notas in NORMAS:
        doc = co.documento_lexml(urn, tipo, numero, data, titulo, orgao, tema, tributos, situacao, notas)
        destino = co.gravar(caminho, doc)
        print(f"[Reforma dez/2026 rodada 2] {destino.relative_to(co.RAIZ)} ({destino.stat().st_size} bytes)")
