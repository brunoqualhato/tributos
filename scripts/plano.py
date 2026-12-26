"""O plano do acervo tributário e contábil: fontes, escopo e metas de integridade.

Este arquivo é a fonte única da verdade para a medição de progresso e cobertura,
estruturado nos 10 pilares essenciais do Sistema Tributário e Contábil Nacional:
1. Legislação Estruturante & Códigos (CTN, Simples Nacional, PAF, Decretos-Leis)
2. Dividendos, Renda do Capital & IRPJ/CSLL (Lucro Real/Presumido, Offshores, RIR)
3. Folha de Pagamento & Encargos Previdenciários (Custeio, RPS, CPRB, FGTS Digital, RAT/FAP)
4. Produtos, Mercadorias & Indústria (Kandir, CONFAZ, RIPI, PIS/COFINS, Aduana, RICMS 27 UFs)
5. Serviços & Retenções na Fonte (ISSQN LC 116, CSRF 4,65%, IRRF 1,5%, CTMs Capitais)
6. Patrimônio, Herança e Veículos (ITCMD 27 UFs, IPVA 27 UFs, ITR, ITBI, IPTU)
7. Combustíveis e Energia (CIDE, Petróleo, RenovaBio, ICMS Monofásico ad rem LC 192, ANP)
8. Tributação Financeira e IOF (RIOF, Leis 5.143/8.894, Câmbio, Renda Fixa/Variável/Cripto)
9. Reforma Tributária e Transição (EC 132/23, LC 214/25, LC 227/26, Split Payment, Comitê Gestor)
10. Normas Contábeis (CFC NBC TG, CPC 00-48), Jurisprudência e Atos da RFB
"""
from collections import namedtuple
from pathlib import Path
import glob

RAIZ = Path(__file__).resolve().parent.parent

ItemPlano = namedtuple("ItemPlano", "setor pilar nome caminho meta fase fonte")

FASES = {
    1: ("Fase 1 — Legislação Estruturante & Códigos", "CF/88, CTN, Leis Complementares, Ordinárias e Regulamentos Federais"),
    2: ("Fase 2 — Normativos Federais e Regulamentação", "Receita Federal (Sijut), CONFAZ, CFC, CPC, ANP e CGSN"),
    3: ("Fase 3 — Legislação Estadual das 27 UFs", "Regulamentos do ICMS (RICMS), Leis de IPVA e ITCMD das 27 UFs"),
    4: ("Fase 4 — Legislação Municipal", "Códigos Tributários Municipais e Regulamentos do ISS/IPTU/ITBI das Capitais"),
    5: ("Fase 5 — Reforma Tributária & Jurisprudência", "EC 132/23, LC 214/25, LC 227/26, Split Payment, STF/STJ Vinculantes e CARF"),
}

PLANO = [
    # =========================================================================
    # PILAR 1: LEGISLAÇÃO ESTRUTURANTE & CÓDIGOS
    # =========================================================================
    ItemPlano("1. Legislação Estruturante & Códigos", "Código Tributário Nacional",
              "CTN integral (Lei 5.172/1966) e LC 104/2001",
              "federal/leis-complementares/ctn", 2, 1, "normas.leg.br"),
    ItemPlano("1. Legislação Estruturante & Códigos", "Simples Nacional e MEI",
              "Estatuto da Microempresa (LC 123/2006), Resolução CGSN 140/2018, LC 216/2025 (Programa Acredita Exportação) e LC 238/2026 (limite do MEI e remissão de créditos)",
              "federal/leis-complementares/simples", 4, 1, "normas.leg.br"),
    ItemPlano("1. Legislação Estruturante & Códigos", "Leis Complementares Gerais",
              "Sigilo Bancário (LC 105), Prescrição (LC 118), MEI (LC 128), Convalidação (LC 160), Protesto (LC 208), Código de Defesa do Contribuinte (LC 225/2026) e Solução de Controvérsias no CTN (LC 236/2026) e PIS/Pasep e Cofins na indústria química e petroquímica (LC 228/2026) e Emenda Constitucional 137/2025 (imunidade de IPVA) e LC 242/2026 (PDP, fomento cultural, transporte aéreo, resíduos sólidos e FIFA 2027)",
              "federal/leis-complementares-gerais", 11, 1, "normas.leg.br"),
    ItemPlano("1. Legislação Estruturante & Códigos", "Benefícios e Incentivos Fiscais",
              "Redução linear de benefícios tributários da União (LC 224/2025 e Decreto 12.808/2025) e regras de exceção de 2026 (LC 229, LC 235, LC 237 e LC 239) Redata (Lei 15.504/2026) e incentivos fiscais ao esporte (LC 222/2025)",
              "federal/beneficios-tributarios", 8, 1, "normas.leg.br"),
    ItemPlano("1. Legislação Estruturante & Códigos", "Decretos-Leis Estruturantes",
              "Delimitação ITR/IPTU (DL 57/66) e Zona Franca de Manaus (DL 288/67)",
              "federal/decretos-leis", 2, 1, "normas.leg.br"),
    ItemPlano("1. Legislação Estruturante & Códigos", "Processo Fiscal, Consulta e CIDE",
              "Processo Administrativo Fiscal (Dec. 70.235/72), Consulta (Dec. 7.574/11) e CIDE (Dec. 5.060/04)",
              "federal/regulamentos/paf_consulta_cide", 3, 1, "normas.leg.br"),
    ItemPlano("1. Legislação Estruturante & Códigos", "Processo Tributário Estadual (PAT/PAF)",
              "Tribunais Administrativos de Fazenda Estadual e Leis do Processo Administrativo Tributário das 27 UFs (TIT/SP, CCRJ, CCMG, CCRF/PR, TAT/SC, TARF/RS, CAT/GO, CONSEF/BA, TARF/DF, CONAT/CE, TATE/PE, TATE/MA, TATE/PA, CRF/AC, etc.)",
              "estaduais/*/leis/pat", 30, 3, "Secretarias de Fazenda Estaduais"),

    # =========================================================================
    # PILAR 2: DIVIDENDOS, RENDA DO CAPITAL & IRPJ/CSLL
    # =========================================================================
    ItemPlano("2. Dividendos & Renda do Capital", "Dividendos e JCP",
              "Isenção de Dividendos e JCP (Lei 9.249/95 e Lei das S/A) e Lei 15.270/2025 (IRRF sobre dividendos e tributação mínima)",
              "federal/leis-ordinarias/dividendos-jcp", 6, 1, "normas.leg.br"),
    ItemPlano("2. Dividendos & Renda do Capital", "Lucro Real e Presumido",
              "Norma Matriz do Lucro Real, IRPJ/CSLL (DL 1.598/77, Leis 7.689/88, 8.981/95, 12.973/14, 14.871/24, 15.079/24 e 15.525/26)",
              "federal/leis-ordinarias/irpj-csll", 13, 1, "normas.leg.br"),
    ItemPlano("2. Dividendos & Renda do Capital", "Offshores e Trusts",
              "Tributação de Renda e Controladas no Exterior (Lei 14.754/2023) e Rearp, empréstimo de títulos e hedge (Lei 15.265/2025)",
              "federal/leis-ordinarias/offshores", 6, 1, "normas.leg.br"),
    ItemPlano("2. Dividendos & Renda do Capital", "Regulamento do IRPJ (RIR)",
              "Regulamento do Imposto sobre a Renda - RIR/2018 integral (Decreto 9.580/2018)",
              "federal/regulamentos/rir", 1, 1, "normas.leg.br"),

    # =========================================================================
    # PILAR 3: FOLHA DE PAGAMENTO & ENCARGOS PREVIDENCIÁRIOS
    # =========================================================================
    ItemPlano("3. Folha & Encargos", "Custeio da Seguridade",
              "Plano de Custeio da Previdência Social e Benefícios (Leis 8.212/91 e 8.213/91, incluindo a Lei 15.371/2026 sobre licença-paternidade e salário-paternidade)",
              "federal/leis-ordinarias/previdencia-custeio", 9, 1, "normas.leg.br"),
    ItemPlano("3. Folha & Encargos", "Regulamento da Previdência (RPS)",
              "Regulamento da Previdência Social - RPS (Decreto 3.048/1999) e Decreto 13.054/2026 (segurado especial em cooperativas)",
              "federal/regulamentos/rps", 2, 1, "normas.leg.br"),
    ItemPlano("3. Folha & Encargos", "IRRF Folha e PLR",
              "Retenção na Fonte sobre Salários, Rescisões e PLR (Lei 10.101/2000 e Tabela Progressiva, incluindo a Lei 15.191/2025)",
              "federal/leis-ordinarias/irrf-folha-plr", 6, 1, "normas.leg.br"),
    ItemPlano("3. Folha & Encargos", "Desoneração da Folha (CPRB)",
              "Contribuição Previdenciária sobre a Receita Bruta - CPRB (Lei 12.546/11 e Lei 14.973/24)",
              "federal/leis-ordinarias/cprb", 5, 1, "normas.leg.br"),
    ItemPlano("3. Folha & Encargos", "FGTS e eSocial",
              "Normas do FGTS (Lei 8.036/1990) e Obrigações Trabalhistas",
              "federal/leis-ordinarias/fgts", 3, 1, "normas.leg.br"),
    ItemPlano("3. Folha & Encargos", "FGTS Digital e Operação",
              "Manuais e Portarias do FGTS Digital (Portaria MTE 240/2024) e eSocial",
              "reguladores/mte-caixa/fgts-esocial", 5, 2, "Caixa / MTE"),
    ItemPlano("3. Folha & Encargos", "RAT, FAP e Sistema S",
              "Normas de Riscos Ambientais, FAP e Contribuições a Terceiros",
              "reguladores/rfb/rat-fap-terceiros", 5, 2, "RFB / MPS"),
    ItemPlano("3. Folha & Encargos", "Pasep Governamental e Terceiro Setor",
              "Pasep Governamental (Lei 9.715/98), Unificação PIS/PASEP (LC 26/75) e PIS Folha Entidades Imunes/Isentas (MP 2.158-35/01 art. 13)",
              "federal/pis-pasep-folha-governamental", 3, 1, "normas.leg.br"),

    # =========================================================================
    # PILAR 4: PRODUTOS, MERCADORIAS & INDÚSTRIA (ICMS, IPI, PIS/COFINS)
    # =========================================================================
    ItemPlano("4. Produtos & Mercadorias", "ICMS e DIFAL",
              "Lei Kandir (LC 87/1996) e Regulamentação do DIFAL (LC 190/2022)",
              "federal/leis-complementares/kandir", 6, 1, "normas.leg.br"),
    ItemPlano("4. Produtos & Mercadorias", "Alíquotas Interestaduais do ICMS",
              "Resoluções do Senado Federal nº 22/1989, 95/1996 e 13/2012",
              "federal/resolucoes-senado/icms", 3, 1, "normas.leg.br"),
    ItemPlano("4. Produtos & Mercadorias", "CONFAZ e ICMS-ST",
              "Convênios ICMS de Substituição Tributária (Convênio 142/18) e Ajustes SINIEF",
              "estaduais/confaz", 61, 2, "confaz.fazenda.gov.br"),
    ItemPlano("4. Produtos & Mercadorias", "IPI e TIPI",
              "Lei do IPI (Lei 4.502/1964), RIPI/2010 integral (Decreto 7.212/2010) e Tabela TIPI, incluindo os Decretos 12.549 e 12.665/2025 (TIPI) e 12.922/2026 (RIPI, tabagismo)",
              "federal/regulamentos/ripi", 8, 1, "normas.leg.br"),
    ItemPlano("4. Produtos & Mercadorias", "PIS/COFINS Monofásico",
              "Regimes Monofásicos de Bebidas, Fármacos e Autopeças (Leis 10.147/00 e 10.485/02)",
              "federal/leis-ordinarias/pis-cofins-monofasico", 5, 1, "normas.leg.br"),
    ItemPlano("4. Produtos & Mercadorias", "Leis Federais Estruturantes",
              "PIS/COFINS Geral (Leis 10.637, 10.833, 9.718), Preços de Transferência (14.596), Transação (13.988) e créditos de PIS/Pasep e Cofins (Lei 15.394/2026)",
              "federal/leis-ordinarias-estruturantes", 16, 1, "normas.leg.br"),
    ItemPlano("4. Produtos & Mercadorias", "Comércio Exterior e Aduana",
              "Regulamento Aduaneiro consolidado (Decreto 6.759/2009), Imposto de Importação e remessas postais internacionais (Lei 15.502/2026)",
              "federal/regulamentos/aduana", 4, 1, "normas.leg.br"),
    ItemPlano("4. Produtos & Mercadorias", "RICMS Estaduais",
              "Regulamentos do ICMS das 27 Unidades Federativas (Todas as 27 UFs e decretos regulamentares)",
              "estaduais/*/ricms", 36, 3, "Secretarias de Fazenda Estaduais"),
    ItemPlano("4. Produtos & Mercadorias", "Leis Orgânicas do ICMS das 27 UFs",
              "Leis Matrizes do ICMS e Leis de Alíquota Modal de todas as 27 Unidades Federativas (26 Estados, DF e leis modificadoras/complementares pós-LC 194/2022 e 192/2022)",
              "estaduais/*/leis/icms", 57, 3, "Assembleias Legislativas Estaduais"),
    ItemPlano("4. Produtos & Mercadorias", "Fundos Agropecuários e de Infraestrutura Estaduais",
              "Fundos Estaduais de Infraestrutura, Agropecuários e de Combate à Pobreza das 27 UFs (FETHAB/MT, FUNDEINFRA/GO, FUNDERSUL/MS, FECOP/MA, FAIN/FUNCEP/BA, FECOEP/SP, FEM/MG, FEEF/FOT/FECP/RJ, FUNDOSOCIAL/SC, AMPARA/RS, FCP/RN, etc.)",
              "estaduais/*/leis/fundos", 17, 3, "Secretarias de Fazenda Estaduais"),
    ItemPlano("4. Produtos & Mercadorias", "Créditos Presumidos Agropecuários e Cadeias Produtivas",
              "Regimes de PIS/COFINS da Carne Bovina (Lei 12.058/09), Aves/Suínos/Café (Lei 12.350/10) e Complexo Soja (Lei 12.865/13)",
              "federal/agro-pis-cofins", 3, 1, "normas.leg.br"),

    # =========================================================================
    # PILAR 5: SERVIÇOS & RETENÇÕES NA FONTE (ISSQN, CSRF, IRRF)
    # =========================================================================
    ItemPlano("5. Serviços & Retenções", "ISSQN Geral",
              "Lei Complementar nº 116/2003, LC 157/2016, LC 175/2020 e LC 218/2025 (local do ISS de guincho, guindaste e içamento)",
              "federal/leis-complementares/iss", 6, 1, "normas.leg.br"),
    ItemPlano("5. Serviços & Retenções", "Retenções Federais na Fonte",
              "Retenção de Serviços e CSRF (Lei 10.833/03)",
              "federal/leis-ordinarias/irrf-servicos", 5, 1, "normas.leg.br"),
    ItemPlano("5. Serviços & Retenções", "CTM e RISS das Capitais",
              "Códigos Tributários Municipais e Regulamentos do ISS de todas as 26 Capitais Estaduais e DF",
              "municipais/*/servicos-iss", 30, 4, "Câmaras e Prefeituras Municipais"),

    # =========================================================================
    # PILAR 6: PATRIMÔNIO, HERANÇA E VEÍCULOS (ITCMD, IPVA, ITR, ITBI, IPTU)
    # =========================================================================
    ItemPlano("6. Patrimônio & Herança", "ITCMD Federal e Delimitação",
              "Resolução Senado 9/92 (Teto 8%) e Delimitação ITR x IPTU (Decreto-Lei 57/66)",
              "federal/resolucoes-senado/itcmd", 2, 1, "normas.leg.br"),
    ItemPlano("6. Patrimônio & Herança", "ITR Federal",
              "Lei do ITR (Lei 9.393/1996) e Regulamento do ITR (Decreto 4.382/2002)",
              "federal/regulamentos/itr", 4, 1, "normas.leg.br"),
    ItemPlano("6. Patrimônio & Herança", "ITCMD Estadual",
              "Leis Estaduais do ITCMD das 27 Unidades Federativas (Todas as 27 UFs)",
              "estaduais/*/leis/itcmd", 27, 3, "Assembleias Legislativas"),
    ItemPlano("6. Patrimônio & Herança", "IPVA Estadual",
              "Leis Estaduais do IPVA das 27 Unidades Federativas (Todas as 27 UFs)",
              "estaduais/*/leis/ipva", 27, 3, "Assembleias Legislativas"),
    ItemPlano("6. Patrimônio & Herança", "ITBI Municipal",
              "Leis Municipais do ITBI das Capitais (SP, RJ, BH)",
              "municipais/*/leis/itbi", 3, 4, "Câmaras Municipais"),
    ItemPlano("6. Patrimônio & Herança", "IPTU Municipal",
              "Leis do IPTU e Plantas Genéricas de Valores das Capitais (SP, RJ, BH)",
              "municipais/*/leis/iptu", 3, 4, "Câmaras Municipais"),

    # =========================================================================
    # PILAR 7: COMBUSTÍVEIS E ENERGIA
    # =========================================================================
    ItemPlano("7. Combustíveis e Energia", "CIDE e Lei do Petróleo",
              "CIDE-Combustíveis (Lei 10.336/01, Dec. 5.060/04), Petróleo (Lei 9.478/97), Combustíveis do Futuro (Lei 14.993/24) e Mercado de Carbono SBCE (Lei 15.042/24) e as reduções de PIS/Cofins e Cide sobre gasolina e etanol hidratado (Decretos 13.116, 13.134 e 13.159/2026)",
              "federal/leis-ordinarias/combustiveis", 13, 1, "normas.leg.br"),
    ItemPlano("7. Combustíveis e Energia", "ICMS Monofásico ad rem",
              "Regime Monofásico Uniforme Nacional de Combustíveis (LC 192/2022)",
              "federal/leis-complementares/combustiveis", 2, 1, "normas.leg.br"),
    ItemPlano("7. Combustíveis e Energia", "Regulação ANP e Setorial",
              "Resoluções da Agência Nacional do Petróleo sobre Controle Fiscal (Res. 795, 858 e 948)",
              "reguladores/anp/resolucoes", 3, 2, "atosoficiais.com.br/anp"),

    # =========================================================================
    # PILAR 8: TRIBUTAÇÃO FINANCEIRA E IOF
    # =========================================================================
    ItemPlano("8. Financeiro e IOF", "Regulamento do IOF (RIOF)",
              "Regulamento do IOF - RIOF integral (Decreto 6.306/2007) e Decreto 12.499/2025 (altera o RIOF)",
              "federal/regulamentos/iof", 2, 1, "normas.leg.br"),
    ItemPlano("8. Financeiro e IOF", "Leis Matrizes do IOF",
              "Leis do IOF sobre Crédito, Câmbio e Títulos (Leis 5.143/66 e 8.894/94)",
              "federal/leis-ordinarias/iof", 2, 1, "normas.leg.br"),
    ItemPlano("8. Financeiro e IOF", "IOF-Câmbio e OCDE",
              "Portaria MF nº 204/2022 (Cronograma de redução das alíquotas do IOF-Câmbio)",
              "federal/portarias/mf", 3, 1, "normas.leg.br"),
    ItemPlano("8. Financeiro e IOF", "Mercados Financeiro e de Capitais",
              "Tributação de Renda Fixa, Renda Variável, Derivativos e Criptoativos",
              "reguladores/rfb/instrucoes-normativas/financeiro", 5, 2, "normas.receita.fazenda.gov.br"),

    # =========================================================================
    # PILAR 9: REFORMA TRIBUTÁRIA E TRANSIÇÃO
    # =========================================================================
    ItemPlano("9. Reforma Tributária", "Marco Constitucional e Leis Complementares",
              "Emenda Constitucional nº 132/2023, LC 214/2025, LC 227/2026, PLP 68, PLP 108, Split Payment, NT NFS-e Nacional, publicações institucionais, Regulamentos da CBS (Decreto 12.955/2026) e do IBS (Res. CGIBS 6/2026) com suas alterações e Resoluções de governança do CGIBS (Regimento Procedimental, financiamento 2027 e tipologia dos atos) e Notas Técnicas de NF-e, CT-e e NFS-e com IBS/CBS (2026), Decreto 13.133/2026 (alíquotas da CBS sobre combustíveis), MP 1.399/2026 (Imposto Seletivo 2027) e Resoluções CGIBS 16 e 17/2026 (competências) e a segunda rodada de alterações dos regulamentos (Decreto 13.194/2026 e Resolução CGIBS 23/2026) e as versões de dezembro de 2026 das Notas Técnicas de NF-e, CT-e e NFS-e (NT NF-e 2026.011, NT NF-e 2026.012, NT NF-e 2026.013 e NT CT-e 2027.001 incluídas, além das atualizações NF-e 2025.002 v1.62, 2026.007 v1.12, 2026.011 v1.01 e CT-e 2026.005 v1.02) e a Resolução do Senado 61/2026 (alíquota de referência da CBS em 2027)",
              "reforma-tributaria", 44, 5, "Congresso Nacional / LexML / CGIBS"),

    # =========================================================================
    # PILAR 10: NORMAS CONTÁBEIS (CPC E CFC) E ATOS REGULATÓRIOS DA RFB
    # =========================================================================
    ItemPlano("10. Contabilidade e Precedentes", "Normas Brasileiras de Contabilidade (CFC)",
              "Resoluções e Normas Técnicas Gerais do CFC (NBC TG 01 a 48, 1000, CTG 07, ITG 10, ITG 19, ITG 22 e Estrutura Conceitual)",
              "contabil/cfc", 51, 2, "cfc.org.br"),
    ItemPlano("10. Contabilidade e Precedentes", "Pronunciamentos Técnicos CPC",
              "Pronunciamentos Técnicos (CPC 00 a 48), Interpretações (ICPC 10, 19, 22) e Orientações (OCPC 07) do CPC",
              "contabil/cpc", 52, 2, "cpc.org.br"),
    ItemPlano("10. Contabilidade e Precedentes", "Precedentes Vinculantes STF / STJ",
              "Súmulas Vinculantes, Temas de Repercussão Geral e Recursos Repetitivos (SV 8, 29, 31, 48, 50, 57, Temas STF/STJ)",
              "jurisprudencia/precedentes-vinculantes", 23, 5, "STF / STJ"),
    ItemPlano("10. Contabilidade e Precedentes", "Súmulas do CARF",
              "Súmulas e Enunciados Vinculantes do Conselho Administrativo de Recursos Fiscais",
              "reguladores/carf/sumulas", 11, 2, "carf.fazenda.gov.br"),
    ItemPlano("10. Contabilidade e Precedentes", "Instruções Normativas da RFB (Gerais)",
              "Instruções Normativas vigentes estruturantes da Receita Federal (exceto financeiro), incluindo as INs RFB 2.297/2025, 2.332 e 2.341/2026 sobre benefícios fiscais e as INs RFB 2.272, 2.288, 2.290, 2.314, 2.325 e 2.346 sobre processo fiscal, restituição, beneficiários finais e autorregularização e as INs RFB 2.281, 2.296, 2.315 e 2.343 (IN 1.700/2017) e 2.259, 2.319, 2.329, 2.342 e 2.351 (GloBE) sobre IRPJ e CSLL e as INs RFB 2.253, 2.257, 2.265 e 2.301/2025 e 2.331/2026 sobre IRPF, retenções na fonte e Rearp e as INs RFB 2.289/2025 e 2.321/2026 (IN 2.110/2022) sobre tributação previdenciária e a IN RFB 2.324/2026 sobre suspensão do IPI e a IN RFB 2.278/2025 sobre a e-Financeira de instituições de pagamento",
              "reguladores/rfb/instrucoes-normativas-gerais", 132, 2, "normas.receita.fazenda.gov.br"),
    ItemPlano("10. Contabilidade e Precedentes", "Atos Executivos e Soluções de Consulta",
              "Soluções de Consulta COSIT/DISIT, Portarias, Atos Declaratórios, Atos Técnicos Conjuntos RFB/CGIBS e atos do Simples Nacional e MEI (Resoluções CGSN 182, 183, 191, 195 e 198 e Portaria Conjunta RFB/PGFN 740/2026) e da regulamentação e do acompanhamento da LC 224/2025 (Portaria MF 1.766, Nota Cosit 207 e Portaria RFB 745/2026) e do processo fiscal e da consensualidade (ADI RFB 2/2026, Portaria RFB 715/2026 e Portaria MF 1.785/2026) e de IRPJ e CSLL (ADI RFB 1, 3 e 5/2026) e da reforma tributária do consumo em dezembro de 2026 (Atos Conjuntos RFB/CGIBS 9 e 10, Atos Técnicos Conjuntos 13 e 14 e Portaria MF 3.543/2026) de 04 a 17/12/2026 (Atos Conjuntos RFB/CGIBS 11 a 18, Atos Técnicos Conjuntos 15 e 16, Portarias Conjuntas MF/CGIBS 16 e 17, ADI RFB 10 e Parecer Cosit 23) e de 18 a 24/12/2026 (Atos Conjuntos RFB/CGIBS 19 a 27, Ato Técnico Conjunto Suara/CGIBS 17, Resolução CGSN 199, Portaria Conjunta STN/RFB 18 e ADI RFB 9)",
              "reguladores/rfb/outros-atos", 689, 2, "normas.receita.fazenda.gov.br"),
]

def resolver_arquivos(caminho_relativo: str) -> set[Path]:
    """Resolve os arquivos Markdown correspondentes ao caminho do plano com precisão e sem sobreposições."""
    if caminho_relativo == "reguladores/rfb/instrucoes-normativas-gerais":
        todos = set(Path(f).resolve() for f in glob.glob(str(RAIZ / "reguladores/rfb/instrucoes-normativas/**/*.md"), recursive=True))
        fin = set(Path(f).resolve() for f in glob.glob(str(RAIZ / "reguladores/rfb/instrucoes-normativas/financeiro/**/*.md"), recursive=True))
        return todos - fin
    elif caminho_relativo == "federal/leis-ordinarias-estruturantes":
        return set(Path(f).resolve() for f in (RAIZ / "federal" / "leis-ordinarias").glob("*.md"))
    elif caminho_relativo == "federal/leis-complementares-gerais":
        return set(Path(f).resolve() for f in (RAIZ / "federal" / "leis-complementares").glob("*.md"))
    elif caminho_relativo == "federal/regulamentos/paf_consulta_cide":
        paf = set(Path(f).resolve() for f in glob.glob(str(RAIZ / "federal/regulamentos/paf/**/*.md"), recursive=True))
        consulta = set(Path(f).resolve() for f in glob.glob(str(RAIZ / "federal/regulamentos/consulta/**/*.md"), recursive=True))
        cide = set(Path(f).resolve() for f in glob.glob(str(RAIZ / "federal/regulamentos/cide/**/*.md"), recursive=True))
        return paf | consulta | cide
    elif caminho_relativo == "federal/regulamentos/itr":
        reg_itr = set(Path(f).resolve() for f in glob.glob(str(RAIZ / "federal/regulamentos/itr/**/*.md"), recursive=True))
        lei_itr = set(Path(f).resolve() for f in glob.glob(str(RAIZ / "federal/leis-ordinarias/itr/**/*.md"), recursive=True))
        return reg_itr | lei_itr
    elif caminho_relativo == "federal/pis-pasep-folha-governamental":
        p1 = RAIZ / "federal/leis-ordinarias/pis-cofins/lei-9715-1998-pasep-governamental.md"
        p2 = RAIZ / "federal/leis-complementares/pis-pasep/lei-complementar-26-1975-unificacao-pis-pasep.md"
        p3 = RAIZ / "federal/leis-ordinarias/pis-cofins/mp-2158-35-2001-art-13-pis-folha-salarios.md"
        return {p.resolve() for p in (p1, p2, p3) if p.exists()}
    elif caminho_relativo == "federal/agro-pis-cofins":
        p1 = RAIZ / "federal/leis-ordinarias/pis-cofins/lei-12058-2009-credito-presumido-bovinos.md"
        p2 = RAIZ / "federal/leis-ordinarias/pis-cofins/lei-12350-2010-credito-presumido-aves-suinos-cafe.md"
        p3 = RAIZ / "federal/leis-ordinarias/pis-cofins/lei-12865-2013-credito-presumido-soja.md"
        return {p.resolve() for p in (p1, p2, p3) if p.exists()}
    elif "*" in caminho_relativo:
        return set(Path(f).resolve() for f in glob.glob(str(RAIZ / caminho_relativo / "**/*.md"), recursive=True))
    else:
        p = RAIZ / caminho_relativo
        if p.is_file() and p.suffix == ".md":
            return {p.resolve()}
        return set(Path(f).resolve() for f in glob.glob(str(p / "**/*.md"), recursive=True))

def contar_documentos(caminho_relativo: str) -> int:
    """Retorna o número de documentos resolvidos para o item."""
    return len(resolver_arquivos(caminho_relativo))
