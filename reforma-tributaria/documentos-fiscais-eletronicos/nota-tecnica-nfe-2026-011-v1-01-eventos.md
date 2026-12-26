---
titulo: "Nota Técnica NF-e/NFC-e nº 2026.011, versão 1.01, de 24 de dezembro de 2026 (Eventos da NF-e e da NFC-e na Reforma Tributária do Consumo)"
esfera: "Federal"
orgao: "Secretaria Especial da Receita Federal do Brasil / ENCAT - CONFAZ"
tipo: "Nota Técnica"
numero: "2026.011"
data: "2026-12-24"
ano: "2026"
tema_tributario: "Reforma Tributária e Transição"
tributos_afetados: ["IBS", "CBS"]
situacao: "Em vigor"
revogada: false
fonte: "https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=04BIflQt1aY="
ementa: "Divulga os eventos da NF-e e da NFC-e da Reforma Tributária do Consumo, com o leiaute e as regras de validação."
data_consulta: "2026-12-26"
versao_texto: "Versão 1.01 (PDF oficial, 24/12/2026)"
---

# Nota Técnica NF-e/NFC-e nº 2026.011, versão 1.01, de 24 de dezembro de 2026 (Eventos da NF-e e da NFC-e na Reforma Tributária do Consumo)

> **Nota editorial.** Texto extraído da camada de texto do PDF oficial da Nota Técnica 2026.011, versão 1.01, divulgado no Portal Nacional da NF-e (53 páginas), consultado em 26/12/2026. A data do documento (24/12/2026) é a de publicação da versão, lida na lista de Notas Técnicas do portal. Nenhum Ato Técnico Conjunto do acervo fixa esta versão. Foram removidos a capa, o sumário, os cabeçalhos e rodapés repetidos e a numeração de página. Os 2 títulos de primeiro nível do sumário viraram seções e o texto de cada uma, com os quadros e os leiautes, ficou em bloco de texto que mantém as colunas do PDF. O texto que antecede esses títulos e não consta do sumário ficou em seção própria (Histórico de Alterações / Cronograma). Figuras e imagens do PDF não foram convertidas. Em caso de dúvida, prevalece o PDF. O portal só entrega o PDF com cookie de sessão; o link da fonte é a página de lista de Notas Técnicas, onde a versão consta como "Publicada em 24/12/2026". Sucede a versão 1.00, aprovada pelo Ato Técnico Conjunto Sufis/CGIBS nº 14/2026 (`reguladores/rfb/outros-atos/2026/ato-154934-14-2026.md`). Complementa a NT 2025.002 (`reforma-tributaria/documentos-fiscais-eletronicos/nota-tecnica-nfe-2025-002-v1-62-leiaute-ibs-cbs-is.md`).

## Histórico de Alterações / Cronograma

```text
Versão                                Histórico de atualizações                                Implantação     Implantação
                                                                                                  Teste         Produção
          Criação dos novos Eventos:
                                                                                               11/01/2027      18/01/2027
          211122 – Solicitação de Apropriação de Crédito de CBS relativo a bens recebidos em
              devolução de vendas anteriores a janeiro/2027;
 1.00
          211134 – Aceite de crédito na apuração por emissão de nota de débito;
          412150 – Apresentação para Desembaraço Fiscal em área incentivada;
          412154 – Conclusão do Desembaraço Fiscal em área incentivada.
          Criação dos novos Eventos:
                                                                                               08/03/2027      05/04/2027
          112124 – Declaração de tributo de bem não internalizado em área incentivada;
          112160 – Informação de Pagamento Antecipado;
          211114 – Solicitação de Estorno de Crédito Presumido apropriado via nota;
          211118 – Solicitação de Estorno de Crédito Presumido apropriado via evento;
          211144 – Solicitação de Estorno de Apropriação de Crédito de Combustível;
          211154 – Solicitação de Estorno de Crédito para bens e serviços que dependem de
              atividade do adquirente (apropriado por solicitação);
          211158 – Solicitação de Estorno de Crédito para bens e serviços que dependem de
              atividade do adquirente (apropriado automaticamente);
 1.00
          211170 – Declaração de IBS incidente sobre entrada de bem em área incentivada;
          211180 – Percentuais de participação na aquisição de consórcio;
          211190 – Solicitação de Estorno de Crédito (Genérico).

          Atualização de campos e regras de validação em eventos existentes: 110001,
             112110, 112130, 112150, 211110, 211124, 211128, 211130, 211140, 211150,
             212120.

          Atualização na descrição do evento: 112120, 112140, 211140, 211150, 212110,
             412120, 412130.
 1.01     Ajustes em regras de validação: 2P21-70, P23-10                                       Imediato        Imediato
```

## 1. Introdução

```text
A Lei Complementar nº 214, de 16 de janeiro de 2025, que institui o Imposto sobre Bens e Serviços
(IBS), a Contribuição Social sobre Bens e Serviços (CBS) e o Imposto Seletivo (IS), e cria o Comitê
Gestor do IBS, estabelece, em seu art. 62 (Seção VIII — Disposições Transitórias), a
obrigatoriedade de a União, os Estados, o Distrito Federal e os Municípios adaptarem os sistemas
autorizadores de Documentos Fiscais Eletrônicos (DF-e) para a adoção de leiaute padronizado, que
permita aos contribuintes informar os dados relativos ao IBS, à CBS e ao IS.

No âmbito da NF-e e da NFC-e, a NT 2025.002 — IBS/CBS especificou os primeiros eventos
relacionados à tributação e à apuração assistida dos novos tributos. A presente Nota Técnica
substitui essa parte da NT 2025.002, consolidando os eventos ali definidos e introduzindo
novos eventos necessários ao atendimento das obrigações decorrentes da Reforma
Tributária do Consumo (RTC).

As datas de entrada em produção dos eventos previstas nesta Nota Técnica referem-se à
disponibilização dos respectivos serviços aos Contribuintes, não representando, necessariamente,
o início da obrigatoriedade de seu registro. As hipóteses de obrigatoriedade, os prazos e as
condições para o registro dos Eventos, bem como os procedimentos a serem adotados em caso de
ausência de registro, deverão observar o disposto na legislação tributária aplicável.
```

## 2. Eventos

```text
Os eventos descritos neste item integram as obrigações acessórias do Imposto sobre Bens e
Serviços (IBS) e da Contribuição sobre Bens e Serviços (CBS). Esses eventos são indispensáveis
para a correta apuração dos tributos e de créditos de imposto. Eles visam garantir a integridade e a
rastreabilidade das operações realizadas pelos contribuintes, servindo como base de dados para o
controle e a transparência do novo modelo tributário.

De acordo com o artigo 348, §1º, da Emenda Constitucional, os contribuintes estarão dispensados
do recolhimento do IBS e da CBS relativamente aos fatos geradores ocorridos entre 1º de janeiro e
31 de dezembro de 2026, desde que cumpram integralmente as obrigações acessórias previstas
na legislação.

Nesse contexto, a apresentação correta e tempestiva dos eventos mencionados neste item é
condição essencial para que o contribuinte possa usufruir da dispensa do recolhimento dos tributos
nesse período de transição. O não cumprimento dessas obrigações poderá implicar a perda desse
benefício, sujeitando o contribuinte ao recolhimento normal dos tributos devidos.

Portanto, os eventos devem ser registrados, a partir de janeiro/2026, sempre que a situação
concreta exigir, respeitando os critérios e prazos estabelecidos pela legislação, como forma de
garantir o direito à dispensa e de contribuir para a efetividade do novo sistema tributário.

2.1. Lista de Eventos

Esta seção apresenta a lista de eventos destinados aos ajustes da apuração assistida do IBS e da CBS. Os eventos desta NT serão autorizados na
SVRS (SEFAZ Virtual do Rio Grande do Sul), com exceção do evento 211122 (Solicitação de Apropriação de Crédito de CBS relativo a bens recebidos
em devolução de vendas anteriores a janeiro/2027), que será autorizado no Ambiente Nacional da NF-e. As URLs de produção e homologação estão
disponíveis no Portal Nacional da NF-e, na aba Serviços, opção Relação de Serviços Web.

   CÓDIGO                                                  EVENTO                                                         AUTOR
    110300       Vinculação do Pagamento (Split) (especificado na NT 2026.006)                             Emitente
    112110       Informação de efetivo pagamento integral para liberar crédito presumido do adquirente     Emitente/Destinatário
    112120       Importação em ALC/ZFM não convertida em isenção                                           Emitente
    112124       Declaração de tributo de bem não internalizado em área incentivada                        Emitente
    112130       Perecimento, perda, roubo ou furto durante o transporte contratado pelo fornecedor        Emitente
    112140       Fornecimento não realizado com pagamento antecipado                                       Emitente
    112150       Atualização da Data de Previsão de Entrega                                                Emitente
    112160       Informação de Pagamento Antecipado                                                        Emitente
    211110       Solicitação de Apropriação de crédito presumido                                           Emitente/Destinatário
    211114       Solicitação de Estorno de Crédito Presumido apropriado via nota                           Emitente/Destinatário
    211118       Solicitação de Estorno de Crédito Presumido apropriado via evento                         Emitente/Destinatário
    211122       Solicitação de Apropriação de Crédito de CBS relativo a bens recebidos em devolução de    Emitente/Destinatário
                 vendas anteriores a janeiro/2027
    211124       Perecimento, perda, roubo ou furto durante o transporte contratado pelo adquirente        Destinatário
    211128       Aceite de débito na apuração por emissão de nota de crédito                               Destinatário
    211130       Imobilização de Item                                                                      Destinatário
    211134       Aceite de crédito na apuração por emissão de nota de débito                               Destinatário
    211140       Solicitação de Apropriação de Crédito de Combustível                                      Destinatário
    211144       Solicitação de Estorno de Apropriação de Crédito de Combustível                           Destinatário
    211150       Solicitação de Apropriação de Crédito para bens e serviços que dependem de atividade do   Destinatário
                 adquirente
    211154       Solicitação de Estorno de Crédito para bens e serviços que dependem de atividade do       Destinatário
                 adquirente (apropriado por solicitação)
    211158       Solicitação de Estorno de Crédito para bens e serviços que dependem de atividade do       Destinatário
                 adquirente (apropriado automaticamente)
    211170       Declaração de IBS incidente sobre entrada de bem em área incentivada                      Destinatário

   CÓDIGO                                                  EVENTO                                                       AUTOR
    211180       Percentuais de participação na aquisição de consórcio                                   Destinatário
    211190       Solicitação de Estorno de Crédito (Genérico)                                            Destinatário
    212110       Manifestação sobre Pedido de Transferência de Crédito de IBS em Operações de Sucessão   Sucessora
    212120       Manifestação sobre Pedido de Transferência de Crédito de CBS em Operações de Sucessão   Sucessora
    412120       Manifestação do Fisco sobre Pedido de Transferência de Crédito de IBS em Operações de   Fisco
                 Sucessão
    412130       Manifestação do Fisco sobre Pedido de Transferência de Crédito de CBS em Operações de   Fisco
                 Sucessão
    412140       Tributação do Simples Nacional (especificado na NT 2026.005)                            Fisco
    412150       Apresentação para Desembaraço Fiscal em área incentivada                                Fisco
    412154       Conclusão do Desembaraço Fiscal em área incentivada                                     Fisco

Criado também um código de Evento de Cancelamento genérico que será utilizado para o cancelamento de qualquer um dos Eventos citados
anteriormente nesta Nota Técnica que admitam cancelamento. Neste Evento deve ser informado o código do Evento a ser cancelado.

 CÓDIGO         EVENTO                               Autor
  110001 Cancelamento de Evento Idem ao Autor do Evento que está sendo cancelado

2.2. Registro de Eventos
O Web Service de Registro de Evento possui uma parte geral, complementada por uma área específica para cada tipo de evento.

A parte geral se mantém a mesma para envio de todos os eventos e está especificada na seção 5.8 do Manual de Orientação do Contribuinte (MOC)
e na seção Web Service – NFeRecepcaoEvento – Parte Geral do MOC Online.

A mensagem de retorno será modificada, conforme apresentado na seção Leiaute Mensagem de Retorno e o leiaute das partes específicas dos
novos eventos está detalhado nas seções seguintes.

Importante:
  Atualmente a empresa pode montar um Lote com até 20 Eventos em cada requisição enviada para o Web Service de Eventos. O uso de Lote de
  documentos a serem autorizados pode resultar em uma dificuldade operacional para as empresas e uma potencial perda de controle, principalmente
  no caso de rejeição de algum evento dentro do Lote. Nesse sentido, futuramente, deverá ser eliminada a possibilidade de uso de Lote para o envio
  dos Eventos.

   Para esses novos Eventos vinculados à Reforma Tributária, orientamos as empresas a não compor Lote, enviando cada Evento individualmente.

2.3. Evento: Informação de efetivo pagamento integral para liberar crédito presumido do adquirente
Função: Permitir que o Emitente da NF-e, ou o Destinatário da NF-e na hipótese de a solicitação de apropriação do crédito presumido ser feita na
  nota fiscal emitida pelo adquirente, informe o efetivo pagamento integral da operação a fim de liberar crédito presumido do adquirente
Modelo: NF-e modelo 55
Autor do Evento: Emitente (se tpNF=”1-Saída”) ou Destinatário (se tpNF=”0-Entrada”) da NF-e
Código do Tipo de Evento: 112110

2.3.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e112110_v1.00.xsd
#     Campo         Ele     Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento      G      P06       1-1    - Detalhes do Evento
P18   versao         A      P17 N     1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento     E      P17 C     1-1   85 Descrição do evento: "Informação de efetivo pagamento integral para liberar crédito presumido do adquirente"

#   Campo           Ele Pai Tipo Ocor. Tam. Descrição/Observação
P20 cOrgaoAutor      E P17 N      1-1   2 Código da UF do autor do Evento
P21 tpAutor          E P17 N      1-1   1 Informar 1=Empresa emitente ou 2=Empresa destinatária.
                                            Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros Órgãos.
P22 verAplic         E P17 C      1-1  1-20 Versão do aplicativo do autor do evento.
P23 indQuitacao      E P17 N      1-1   1 Indicador de efetiva quitação do pagamento integral da operação referente a NF-e referenciada.
                                            Valor deve ser igual a "1".

2.3.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.3.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

#         Regra de Validação                                                                       Aplic. Msg Descrição Erro
P01-01    Se ano menor que 2028:                                                                   Obrig. 1354 Rejeição: Evento não disponível
           - Este Evento só pode ser utilizado em Produção a partir de 2028
          Exceção: não se aplica em Homologação.
P12-10    Modelo DFe = 65-NFCe                                                                     Obrig.   491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                                autorização
P23-05    Valor informado em “indQuitacao” inválido                                                Obrig.   215 Rejeição: Falha no esquema XML
                                                                                                                Observação: Validação realizada pelo Schema XML
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de Emissão
    inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-05 Acesso BD de NF-e (Chave: Chave de Acesso):                                                  Obrig. 574 Rejeição: Autor do evento diverge do emitente da NF-e
              - Se tpAutor=”1-Empresa Emitente”:
                - CNPJ/CPF do Autor diverge do CNPJ/CPF do Emitente da NF-e
            Observação: No caso de Nota Fiscal Avulsa (NFA) com CNPJ da SEFAZ na Chave de
                Acesso deve ser considerado o CNPJ ou CPF do Emitente.
2P21-10 Se tpAutor=”2-Empresa Destinatário”:                                                         Obrig. 575 Rejeição: Autor do evento diverge do destinatário da NF-e
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Destinatário da NF-e
2P21-30 Se a NF-e for de saída (tpNF=”1-Saída”):                                                     Obrig. 1347 Rejeição: Autor do evento incompatível com a operação
              - Tipo do Autor do Evento difere de “1-Emitente” (tpAutor <> 1)
2P21-40 Se a NF-e for de Entrada (tpNF=”0-Entrada”):                                                 Obrig. 1347 Rejeição: Autor do evento incompatível com a operação
              - Tipo do Autor do Evento difere de “2-Destinatário” (tpAutor <> 2)

2.4. Evento: Importação em ALC/ZFM não convertida em isenção
Função: Permitir que o adquirente das regiões incentivadas (ALC/ZFM) informe que a tributação na importação não se converteu em isenção de um
  determinado item por não atender às condições da legislação.
Modelo: NF-e modelo 55
Autor do Evento: Emitente da NF-e (adquirente)
Código do Tipo de Evento: 112120
Observação: Evento incremental, passível de cancelamento.

2.4.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e112120_v1.00.xsd
#     Campo                 Ele   Pai Tipo Ocor.  Tam. Descrição/Observação
P17   detEvento              G    P06       1-1         Detalhes do Evento
P18   versao                 A    P17 N     1-1    2v2 Versão do leiaute do evento (P16)
P19   descEvento             E    P17 C     1-1    47 Descrição do evento: "Importação em ALC/ZFM não convertida em isenção"
P20   cOrgaoAutor            E    P17 N     1-1     2   Código da UF do autor do Evento
P21   tpAutor                E    P17 N     1-1     1   Informar 1=Empresa Emitente.
                                                        Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros
                                                        Órgãos.
P22 verAplic                E     P17   C    1-1  1-20 Versão do aplicativo do autor do evento.
P23 gConsumo                G     P17       1-990       Informações por item da NF-e de importação
                                                        Nota: a quantidade de ocorrências não pode ser maior que a quantidade de itens da NF-e de aquisição.
P24   nItem                 A     P23   N    1-1   1-3 Corresponde ao atributo “nItem” do elemento “det” da NF-e de importação
P25   vIBS                  E     P23   N    1-1  13v2 Valor do IBS correspondente à quantidade que não atendeu aos requisitos para a conversão em isenção
P26   vCBS                  E     P23   N    1-1  13v2 Valor do CBS correspondente à quantidade que não atendeu aos requisitos para a conversão em isenção
P27   gControleEstoque      G     P23        1-1        Informações de quantidade de estoque influenciadas pelo evento
P28   qtde                  E     P27   N    1-1 11v0-4 Informar a quantidade que não atendeu aos requisitos para a conversão em isenção
P29   unidade               E     P27   C    1-1  1 - 6 Informar a unidade relativa ao campo gConsumo

2.4.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.4.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

   #      Regra de Validação                                                                          Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                        Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                                 autorização
P24-05    Atributo “nItem” duplicado                                                                  Obrig. 215 Rejeição: Falha no esquema XML
                                                                                                                 Observação: Validação realizada pelo Schema XML
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-05 Acesso BD de NF-e (Chave: Chave de Acesso):                                                   Obrig. 574 Rejeição: Autor do evento diverge do emitente da NF-e
           - Se tpAutor=”1-Empresa Emitente”:
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Emitente da NF-e
         Observação: No caso de Nota Fiscal Avulsa (NFA) com CNPJ da SEFAZ na Chave de Acesso
             deve ser considerado o CNPJ ou CPF do Emitente.

2.5. Evento: Declaração de tributo de bem não internalizado em área incentivada
Função: Permitir ao fornecedor informar que não ocorreu a internalização em área incentivada, nos termos do art. 445 § 4º, podendo retificar as
  informações do grupo gTribRegular da NF-e referenciada.
Modelo: NF-e modelo 55
Autor do Evento: Emitente da NF-e (fornecedor).
Código do Tipo de Evento: 112124
Observação: Evento passível de cancelamento, podendo ter somente 1 ativo (não cancelado) por vez.

2.5.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e112124_v1.00.xsd
#     Campo                   Ele   Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento                G    P06       1-1       Detalhes do Evento
P18   versao                   A    P17 N     1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento               E    P17 C     1-1   66 Descrição do evento: "Declaração de tributo de bem não internalizado em área incentivada"

#     Campo                   Ele Pai Tipo Ocor. Tam. Descrição/Observação
P20   cOrgaoAutor              E P17 N      1-1    2 Código da UF do autor do Evento
P21   tpAutor                  E P17 N      1-1    1 Informar 1=Empresa Emitente
                                                      Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros
                                                      Órgãos.
P22   verAplic                 E P17 C      1-1  1-20 Versão do aplicativo do autor do evento.
P23   indInternalizacao        E P17 N      1-1    1 Indicador de internalização em área incentivada.
                                                      Informar 0=Não internalizado
P24   gTribRegular             G P17    -  1-990   -  Grupo de informações da Tributação Regular.
                                                      Observação: Informar somente no caso de retificação dos dados que constam na NF-e por item.
P25   nItem                    A P24 N      1-1   1-3 Corresponde ao atributo “nItem” do elemento “det” do documento referenciado.
P26   CSTReg                   E P24 N      1-1    3 Código de Situação Tributária do IBS e CBS
P27   cClassTribReg            E P24 N      1-1    6 Código de Classificação Tributária do IBS e CBS
P28   pAliqEfetRegIBSUF        E P24 N      1-1 3v2-4 Valor da alíquota do IBS da UF (em percentual)
P29   vTribRegIBSUF            E P24 N      1-1 13v2 Valor do Tributo do IBS da UF
P30   pAliqEfetRegIBSMun       E P24 N      1-1 3v2-4 Valor da alíquota do IBS do Município (em percentual)
P31   vTribRegIBSMun           E P24 N      1-1 13v2 Valor do Tributo do IBS do Município
P32   pAliqEfetRegCBS          E P24 N      1-1 3v2-4 Valor da alíquota da CBS (em percentual)
P33   vTribRegCBS              E P24 N      1-1 13v2 Valor do Tributo da CBS

2.5.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.5.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

   #      Regra de Validação                                                                        Aplic.   Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                      Obrig.   491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                                 autorização
P25-05    Atributo “nItem” duplicado                                                                Obrig.   215 Rejeição: Falha no esquema XML
                                                                                                                 Observação: Validação realizada pelo Schema XML

     #   Regra de Validação                                                                             Aplic. Msg Descrição Erro
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-05 Acesso BD de NF-e (Chave: Chave de Acesso):                                                     Obrig. 574 Rejeição: Autor do evento diverge do emitente da NF-e
           - Se tpAutor=”1-Empresa Emitente”:
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Emitente da NF-e
         Observação: No caso de Nota Fiscal Avulsa (NFA) com CNPJ da SEFAZ na Chave de Acesso
             deve ser considerado o CNPJ ou CPF do Emitente.
*** Banco de Dados: Evento
3P15-10 Acesso BD de Eventos (Chave: Chave de Acesso, tpEvento):                                        Obrig. 825 Rejeição: Não permitido mais de um Evento deste tipo
           - Existe outro Evento (não cancelado) de “112124-Declaração de tributo de bem não                         para a NF-e
             internalizado em área incentivada” para a NF-e.
         Observação: Se existirem Eventos anteriores, eles devem estar cancelados (deve existir também
             o Evento 110001 para cada evento anterior).

2.6. Evento: Perecimento, perda, roubo ou furto durante o transporte contratado pelo fornecedor
Função: Permitir ao fornecedor informar quando um bem for objeto de roubo, perda, furto ou perecimento antes da entrega, durante o transporte
  contratado pelo fornecedor. O evento atual está relacionado aos bens móveis materiais que foram objeto de perecimento, perda, roubo ou furto em
  trânsito, em fornecimentos com frete CIF.
Modelo: NF-e modelo 55
Autor do Evento: Emitente da NF-e em notas de saída
Código do Tipo de Evento: 112130
Observação: Evento incremental, passível de cancelamento.

2.6.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e112130_v1.00.xsd
#     Campo                 Ele   Pai Tipo Ocor.   Tam. Descrição/Observação
P17   detEvento              G    P06       1-1         Detalhes do Evento
P18   versao                 A    P17 N     1-1     2v2 Versão do leiaute do evento (P16)
P19   descEvento             E    P17 C     1-1     82 Descrição do evento: "Perecimento, perda, roubo ou furto durante o transporte contratado pelo fornecedor"
P20   cOrgaoAutor            E    P17 N     1-1      2  Código da UF do autor do Evento
P21   tpAutor                E    P17 N     1-1      1  Informar 1=Empresa emitente.

#    Campo                  Ele Pai Tipo Ocor.   Tam. Descrição/Observação
                                                       Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros
                                                       Órgãos.
P22 verAplic                E   P17    C    1-1  1-20 Versão do aplicativo do autor do evento.
P22a dPerda                 E   P17    D    1-1   10 Data da ocorrência do perecimento, perda, roubo ou furto. Formato: “AAAA-MM-DD”.
P23 gPerecimento            G   P17        1-990       Informações por item da Nota de Fornecimento
P24 nItem                   A   P23    N    1-1   1-3 Corresponde ao atributo “nItem” do elemento “det” na nota de fornecimento
P25 vIBS                    E   P23    N    1-1  13v2 Valor do IBS na Nota de Fornecimento correspondente à quantidade que foi objeto de roubo, perda, furto ou
                                                       perecimento.
P26 vCBS                    E   P23    N    1-1  13v2 Valor da CBS na Nota de Fornecimento correspondente à quantidade que foi objeto de roubo, perda, furto ou
                                                       perecimento.
P26a vIS                    E   P23    N    0-1  13v2 Valor do IS na Nota de Fornecimento correspondente à quantidade que foi objeto de roubo, perda, furto ou perecimento.
P27 gControleEstoque        G   P23         1-1        Informações de quantidade de estoque influenciadas pelo evento
P28 qPerecimento            E   P27    N    1-1 11v0-4 Informar a quantidade total que foi objeto de roubo, perda, furto ou perecimento
P29 uPerecimento            E   P27    C    1-1   1-6 Informar a unidade relativa ao campo qPerecimento
P30 gEstornoCred            G   P27        1-990       Informações do crédito a ser estornado de IBS/CBS referente às aquisições para este item
P30a refNFe                 E   P30    C    1-1   44 Chave de acesso da nota de aquisição a ser estornada
P31 vIBS                    E   P30    N    1-1  13v2 Valor do crédito IBS referente às aquisições a ser estornado correspondente à quantidade que foi objeto de roubo, perda,
                                                       furto ou perecimento
P32 vCBS                    E   P30    N    1-1  13v2 Valor do crédito CBS referente às aquisições a ser estornado correspondente à quantidade que foi objeto de roubo,
                                                       perda, furto ou perecimento

2.6.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.6.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

   #      Regra de Validação                                                                        Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                      Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                                autorização
P24-05    Atributo “nItem” duplicado                                                                Obrig. 215 Rejeição: Falha no esquema XML
                                                                                                                Observação: Validação realizada pelo Schema XML
P30a-10 Para cada ocorrência do grupo gEstornoCred (id: P30):                                       Obrig. 1348 Rejeição: Chave de Acesso referenciada inválida [nOcor:nnn]
         - Chave de Acesso referenciada (tag: refNFe, id: P30a) inválida (UF, Ano/Mês, CNPJ/CPF,
           DV, ...)

     #   Regra de Validação                                                                        Aplic. Msg Descrição Erro
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-05 Acesso BD de NF-e (Chave: Chave de Acesso):                                                Obrig. 574 Rejeição: Autor do evento diverge do emitente da NF-e
           - Se tpAutor=”1-Empresa Emitente”:
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Emitente da NF-e
         Observação: No caso de Nota Fiscal Avulsa (NFA) com CNPJ da SEFAZ na Chave de
             Acesso deve ser considerado o CNPJ ou CPF do Emitente.

2.7. Evento: Fornecimento não realizado com pagamento antecipado
Função: Permitir ao fornecedor informar que um pagamento antecipado não teve o respectivo fornecimento realizado.
Modelo: NF-e modelo 55
Autor do Evento: Emitente da Nota de Débito do tipo “06-Pagamento antecipado”
Código do Tipo de Evento: 112140
Observação: Evento incremental, passível de cancelamento.

2.7.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e112140_v1.00.xsd
#     Campo                 Ele   Pai Tipo Ocor.  Tam. Descrição/Observação
P17   detEvento              G    P06       1-1         Detalhes do Evento
P18   versao                 A    P17 N     1-1    2v2 Versão do leiaute do evento (P16)
P19   descEvento             E    P17 C     1-1    51 Descrição do evento: "Fornecimento não realizado com pagamento antecipado"
P20   cOrgaoAutor            E    P17 N     1-1     2   Código da UF do autor do Evento
P21   tpAutor                E    P17 N     1-1     1   Informar 1=Empresa Emitente
                                                        Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros
                                                        Órgãos.
P22   verAplic              E     P17   C    1-1  1-20 Versão do aplicativo do autor do evento.
P23   gItemNaoFornecido     G     P17       1-990       Informações por item da Nota de Pagamento antecipado
P24   nItem                 A     P23   N    1-1   1-3 Corresponde ao atributo “nItem” do elemento “det” do documento referenciado.
P25   vIBS                  E     P23   N    1-1  13v2 Valor do IBS na nota de débito de pagamento antecipado correspondente à quantidade que não foi fornecida
P26   vCBS                  E     P23   N    1-1  13v2 Valor da CBS na nota de débito de pagamento antecipado correspondente à quantidade que não foi fornecida
P27   gControleEstoque      G     P23        1-1        Informações de quantidade de estoque influenciadas pelo evento
P28   qNaoFornecida         E     P27   N    1-1 11v0-4 Informar a quantidade que não foi fornecida e teve o imposto antecipado

#   Campo                   Ele Pai Tipo Ocor.    Tam. Descrição/Observação
P29 uNaoFornecida            E P27 C      1-1      1-6 Informar a unidade relativa ao campo qNaoFornecida

2.7.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.7.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

   #      Regra de Validação                                                                      Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                    Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                             autorização
P24-05    Atributo “nItem” duplicado                                                              Obrig. 215 Rejeição: Falha no esquema XML
                                                                                                             Observação: Validação realizada pelo Schema XML
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-05 Acesso BD de NF-e (Chave: Chave de Acesso):                                                Obrig. 574 Rejeição: Autor do evento diverge do emitente da NF-e
           - Se tpAutor=”1-Empresa Emitente”:
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Emitente da NF-e
         Observação: No caso de Nota Fiscal Avulsa (NFA) com CNPJ da SEFAZ na Chave de
             Acesso deve ser considerado o CNPJ ou CPF do Emitente.

2.8. Evento: Atualização da Data de Previsão de Entrega
Função: Permitir ao fornecedor atualizar a data da previsão de entrega ou disponibilização do bem ao adquirente, de forma a remover o débito do
  mês em que foi previsto inicialmente. A data de previsão de entrega será desconsiderada caso o débito já tenha sido lançado na apuração assistida,
  ou seja, caso a data informada seja posterior a uma data de previsão já vencida.
Modelo: NF-e modelo 55
Autor do Evento: Emitente da NF-e
Código do Tipo de Evento: 112150
Observação: Evento substitutivo, não passível de cancelamento.

2.8.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e112150_v1.00.xsd
#     Campo          Ele    Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento       G     P06       1-1       Detalhes do Evento
P18   versao          A     P17 N     1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento      E     P17 C     1-1   42 Descrição do evento: "Atualização da Data de Previsão de Entrega"
P20   cOrgaoAutor     E     P17 N     1-1    2 Código da UF do autor do Evento
P21   tpAutor         E     P17 N     1-1    1 Informar 1=Empresa Emitente
                                                Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros Órgãos.
P22 verAplic         E      P17 C     1-1 1-20 Versão do aplicativo do autor do evento.
P23 dPrevEntrega     E      P17 D     1-1   10 Data da previsão de entrega ou disponibilização do bem. Formato: “AAAA-MM-DD”.

2.8.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.8.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

#         Regra de Validação                                                                         Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                       Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                                autorização
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-05 Se tpAutor=”1-Empresa Emitente”:                                                             Obrig. 574 Rejeição: Autor do evento diverge do emitente da NF-e
           - CNPJ/CPF do Autor diverge do CNPJ/CPF do Emitente da NF-e
         Observação: No caso de Nota Fiscal Avulsa (NFA) com CNPJ da SEFAZ na Chave de
             Acesso deve ser considerado o CNPJ ou CPF do Emitente.
2P23-10 Data de previsão de entrega (tag: dPrevEntrega) superior a 3 meses a partir da data de       Obrig. 1154 Rejeição: Data de previsão de entrega posterior ao permitido
         emissão da NF-e
         Observação: Caso a nota não seja encontrada, considerar o ano-mês da chave de acesso.
2P23-20 Data de previsão de entrega (tag: dPrevEntrega) anterior à data de emissão da NF-e           Obrig. 1155 Rejeição: Data de previsão de entrega anterior ao permitido
         Observação 1: não considerar a hora nesta validação, somente a data.
         Observação 2: Caso a nota não seja encontrada, considerar o ano-mês da chave de acesso.

2.9. Evento: Informação de Pagamento Antecipado
Função: Permitir que o emitente da NF-e relacione as notas de pagamento antecipado às notas de fornecimento, a fim de abater as parcelas de
  antecipação de pagamento, conforme Art. 10. § 4º.
Modelo: NF-e modelo 55
Autor do Evento: Emitente da NF-e
Código do Tipo de Evento: 112160
Observação: Evento incremental, passível de cancelamento.

2.9.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e112160_v1.00.xsd
#     Campo             Ele     Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento          G      P06       1-1       Detalhes do Evento
P18   versao             A      P17 N     1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento         E      P17 C     1-1   34 Descrição do evento: "Informação de Pagamento Antecipado"
P20   cOrgaoAutor        E      P17 N     1-1    2 Código da UF do autor do Evento
P21   tpAutor            E      P17 N     1-1    1 Informar 1=Empresa Emitente
                                                    Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros Ór-
                                                    gãos.
P22 verAplic                E   P17 C     1-1 1-20 Versão do aplicativo do autor do evento.
P23 gPagAntecipado          G   P17 G 1-990         Grupo de notas de antecipação de pagamento. Informado para abater as parcelas de antecipação de pagamento,
                                                    conforme Art. 10. § 4º
P24 nItem                   A   P23 N     1-1   1-3 Corresponde ao atributo “nItem” do elemento “det” da Nota de Fornecimento
P25 gRefNFe                 G   P23 G    1-99       Grupo de referências de notas de antecipação de pagamento
P26 refNFe                  E   P25 C     1-1   44 Referência a uma NF-e (modelo 55) emitida anteriormente, referente a pagamento antecipado.

2.9.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.9.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

#         Regra de Validação                                                                        Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                      Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                                autorização
P24-05    Atributo “nItem” duplicado                                                                Obrig. 215 Rejeição: Falha no esquema XML
                                                                                                                Observação: Validação realizada pelo Schema XML
P26-10   Para cada ocorrência do grupo gPagAntecipado (id: P23):                                    Obrig. 1348 Rejeição: Chave de Acesso referenciada inválida [nOcor:nnn]
           - Para cada ocorrência do grupo gRefNFe (id: P25):
              - Chave de Acesso referenciada (tag: refNFe, id: P26) inválida (UF, Ano/Mês, CNPJ/CPF,
             DV, ...)
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-05 Acesso BD de NF-e (Chave: Chave de Acesso):                                                  Obrig. 574 Rejeição: Autor do evento diverge do emitente da NF-e
           - Se tpAutor=”1-Empresa Emitente”:
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Emitente da NF-e
         Observação: No caso de Nota Fiscal Avulsa (NFA) com CNPJ da SEFAZ na Chave de
             Acesso deve ser considerado o CNPJ ou CPF do Emitente.
*** Banco de Dados: NF-e de Antecipação de Pagamento
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
3P26-10 Para cada ocorrência do grupo gPagAntecipado (id: P23):                                      Obrig. 1349 Rejeição: Nota referenciada não é de antecipação de
           - Para cada ocorrência do grupo gRefNFe (id: P25):                                                    pagamento [nOcor:nnn]
              - Acesso BD de NF-e (Chave: gPagAntecipado/gRefNFe/refNFe):
                - Finalidade da refNFe difere de:
                  * Nota de Débito do tipo “06-Pagamento Antecipado” (tpNFDebito <> 06)

2.10. Evento: Solicitação de Apropriação de crédito presumido
Função: Evento a ser gerado pelo destinatário da NF-e, em relação às notas fiscais de aquisição emitidas por terceiros que lhe gerem o direito à
  apropriação de crédito presumido, ou pelo emitente da NF-e, em relação às notas fiscais de aquisição emitidas pelo próprio adquirente que lhe
  gerem o direito à apropriação de crédito presumido.
Autor do Evento: Emitente (se tpNF=”0-Entrada”) ou Destinatário (se tpNF=”1-Saída”) da NF-e
Modelo: NF-e modelo 55
Código do Tipo de Evento: 211110

Observação: Evento incremental, não passível de cancelamento. Em caso de erro no preenchimento, emitir evento “211118 - Solicitação de Estorno
  de Crédito presumido apropriado via evento”.

2.10.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e211110_v1.00.xsd
#     Campo            Ele   Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento         G    P06       1-1       Detalhes do Evento
P18   versao            A    P17 N     1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento        E    P17 C     1-1   47 Descrição do evento: "Solicitação de Apropriação de crédito presumido"
P20   cOrgaoAutor       E    P17 N     1-1    2 Código da UF do autor do Evento
P21   tpAutor           E    P17 N     1-1    1 Informar 1=Empresa Emitente ou 2=Empresa destinatária.
                                                 Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros
                                                 Órgãos.
P22 verAplic            E    P17 C     1-1  1-20 Versão do aplicativo do autor do evento.
P23 gCredPresOper       G    P17      1-990      Informações de crédito presumido por item
P24 nItem               A    P23 N     1-1   1-3 Corresponde ao atributo “nItem” do elemento “det” do documento referenciado.
P25 vBCCredPres         E    P23 N     1-1 13v2 Valor da base de cálculo do item
P25a cCredPres          E    P23 N     1-1    2 Código de Classificação do Crédito presumido, conforme tabela cCredPres (Anexo IV)
P26 gIBSCredPres        G    P23       0-1       Grupo de Informações do Crédito Presumido do IBS
P28 pCredPres           E    P26 N     1-1 3v2-4 Percentual do Crédito Presumido
P29 vCredPres           E    P26 N     1-1 13v2 Valor do Crédito Presumido
P30 gCBSCredPres        G    P23       0-1       Grupo de Informações do Crédito Presumido da CBS
P31 pCredPres           E    P30 N     1-1 3v2-4 Percentual do Crédito Presumido
P32 vCredPres           E    P30 N     1-1 13v2 Valor do Crédito Presumido
     -x-
P33 xDecPag             E    P17   C    0-1   549, Declaração de Pagamento ao Fornecedor.
                                              557 Observação: Preencher conforme exigência do indicador indDecPag da tabela cCredPres, mediante o uso de um dos literais
                                                      apresentados a seguir:
                                                     Texto com acentuação:
                                                      “Declaro, para fins de apropriação do crédito presumido solicitado, relativo à operação registrada no documento fiscal
                                                      eletrônico a que se refere este evento: I - já ter efetuado o pagamento integral do valor da operação ao fornecedor, nos
                                                      termos do art. 126, § 5º, II, da Lei Complementar nº 214, de 16 de janeiro de 2025; II - estar ciente de que a prestação de
                                                      declaração falsa sujeita-me às penalidades administrativas e sanções penais previstas na legislação, sem prejuízo do
                                                      estorno do crédito indevidamente apropriado com os acréscimos legais.”
                                                     Texto sem acentuação:
                                                      “Declaro, para fins de apropriacao do credito presumido solicitado, relativo a operacao registrada no documento fiscal
                                                      eletronico a que se refere este evento: I - ja ter efetuado o pagamento integral do valor da operacao ao fornecedor, nos

#    Campo              Ele Pai Tipo Ocor. Tam. Descrição/Observação
                                                   termos do art. 126, paragrafo 5o, II, da Lei Complementar no 214, de 16 de janeiro de 2025; II - estar ciente de que a
                                                   prestacao de declaracao falsa sujeita-me as penalidades administrativas e sancoes penais previstas na legislacao, sem
                                                   prejuizo do estorno do credito indevidamente apropriado com os acrescimos legais.”

2.10.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.10.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

#         Regra de Validação                                                                        Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                      Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                                autorização
P24-05    Atributo “nItem” duplicado                                                                Obrig. 215 Rejeição: Falha no esquema XML
                                                                                                                Observação: Validação realizada pelo Schema XML
P25a-10 Informado cCredPres inexistente (tag: gCredPresOper/cCredPres)                              Obrig. 1055 Rejeição: Código de Crédito Presumido (cCredPres) da
        Observação: Consultar tabela de Crédito Presumido do IBS e da CBS.                                      Operação inexistente [nItem: 999]
P26-10 Se cCredPres possui indicador que não permite o uso de crédito presumido para o IBS          Obrig. 1053 Rejeição: Crédito Presumido para o IBS informado
        (ind_gIBSCredPres = 0):                                                                                 indevidamente [nItem: 999]
           - Crédito presumido para o IBS informado indevidamente (grupo:
             gCredPresOper/gIBSCredPres)
        Observação 01: Consultar Tabela de Crédito Presumido do IBS e da CBS.
P26-20 Se cCredPres possui indicador que exige o uso de crédito presumido para o IBS                Obrig. 1054 Rejeição: Crédito Presumido para o IBS não informado
        (ind_gIBSCredPres = 1):                                                                                 [nItem: 999]
           - Crédito presumido para o IBS não informado (grupo: gCredPresOper/gIBSCredPres)
        Observação 01: Consultar Tabela de Crédito Presumido do IBS e da CBS.
P29-10 Se informado grupo gIBSCredPres:                                                             Obrig. 1358 Rejeição: Valor do crédito presumido do IBS difere do
          - O valor de gIBSCredPres/vCredPres deve ser resultante de:                                           calculado [nItem: 999]
             gIBSCredPres/vCredPres = vBCCredPres * gIBSCredPres/pCredPres
        Observação: Aceitar uma tolerância de 0,01 a mais ou a menos.
P30-10 Se cCredPres possui indicador que não permite o uso de crédito presumido para a CBS          Obrig. 1050 Rejeição: Crédito Presumido para a CBS informado
        (ind_gCBSCredPres = 0):                                                                                 indevidamente [nItem: 999]
           - Crédito presumido para a CBS informado indevidamente (grupo:
             gCredPresOper/gCBSCredPres)
        Observação: Consultar Tabela de Crédito Presumido do IBS e da CBS.

#        Regra de Validação                                                                          Aplic. Msg Descrição Erro
P30-20   Se cCredPres possui indicador que exige o uso de crédito presumido para a CBS               Obrig. 1058 Rejeição: Crédito Presumido para a CBS não informado
         (ind_gCBSCredPres = 1):                                                                                 [nItem: 999]
            - Crédito presumido para a CBS não informado (grupo: gCredPresOper/gCBSCredPres)
         Observação 01: Consultar Tabela de Crédito Presumido do IBS e da CBS.
P32-10 Se informado gCBSCredPres:                                                                    Obrig. 1359 Rejeição: Valor do crédito presumido da CBS difere do
           - O valor de gCBSCredPres/vCredPres deve ser resultante de:                                           calculado [nItem: 999]
              gCBSCredPres/vCredPres = vBCCredPres * gCBSCredPres/pCredPres.
         Observação 01: Aceitar uma tolerância de 0,01 a mais ou a menos.
P33-05 Se informada a Declaração de Pagamento ao Fornecedor (campo: xDecPag):                        Obrig. 215 Rejeição: Falha no esquema XML
            - Valor informado em “xDecPag” não corresponde ao literal esperado                                   Observação: Validação realizada pelo Schema XML
P33-10 Se o cCredPres possuir indicador que não exige a Declaração de Pagamento ao Fornecedor        Obrig. 1324 Rejeição: Declaração de Pagamento ao Fornecedor
         (indDecPag=0):                                                                                          informada indevidamente
            - Declaração de Pagamento ao Fornecedor informada indevidamente (tag: xDecPag)
         Observação 01: Consultar a Tabela de Crédito Presumido do IBS e da CBS.
P33-20 Se o cCredPres possui indicador que exige a Declaração de Pagamento ao Fornecedor Obrig. 1325 Rejeição: Declaração de Pagamento ao Fornecedor não
         (indDecPag=1):                                                                                          informada
            - Declaração de Pagamento ao Fornecedor não informada (tag: xDecPag)
         Observação 01: Consultar a Tabela de Crédito Presumido do IBS e da CBS.
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-05 Se tpAutor=”1-Empresa Emitente”:                                                             Obrig. 574 Rejeição: Autor do evento diverge do emitente da NF-e
            - CNPJ/CPF do Autor diverge do CNPJ/CPF do Emitente da NF-e
         Observação: No caso de Nota Fiscal Avulsa (NFA) com CNPJ da SEFAZ na Chave de
              Acesso deve ser considerado o CNPJ ou CPF do Emitente.
2P21-10 Se tpAutor=2-Empresa Destinatário:                                                           Obrig. 575 Rejeição: Autor do evento diverge do destinatário da NF-e
            - CNPJ/CPF do Autor diverge do CNPJ/CPF do Destinatário da NF-e
2P21-30 Se a NF-e for de saída (tpNF=”1-Saída”):                                                     Obrig. 1347 Rejeição: Autor do evento incompatível com a operação
            - Tipo do Autor do Evento difere de “2-Destinatário” (tpAutor <> 2)
2P21-40 Se a NF-e for de Entrada (tpNF=”0-Entrada”):                                                 Obrig. 1347 Rejeição: Autor do evento incompatível com a operação
            - Tipo do Autor do Evento difere de “1-Emitente” (tpAutor <> 1)

2.11. Evento: Solicitação de Estorno de Crédito presumido apropriado via nota
Função: Evento a ser gerado pelo destinatário da NF-e em relação às notas fiscais de aquisição de emissão de terceiros e que tenham solicitação de
  apropriação de crédito presumido na nota, ou pelo emitente da NF-e em relação às notas fiscais de aquisição emitidas pelo próprio adquirente e
  que lhe gerem o direito à apropriação de crédito presumido.
Autor do Evento: Emitente (se tpNF=”0-Entrada”) ou Destinatário (se tpNF=”1-Saída”) da NF-e
Modelo: NF-e modelo 55
Código do Tipo de Evento: 211114

Observação: Evento incremental, não passível de cancelamento.

2.11.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e211114_v1.00.xsd
#     Campo             Ele   Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento          G    P06       1-1       Detalhes do Evento
P18   versao             A    P17 N     1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento         E    P17 C     1-1   63 Descrição do evento: "Solicitação de Estorno de Crédito presumido apropriado via nota"
P20   cOrgaoAutor        E    P17 N     1-1    2 Código da UF do autor do Evento
P21   tpAutor            E    P17 N     1-1    1 Informar 1=Empresa Emitente ou 2=Empresa destinatária.
                                                  Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros
                                                  Órgãos.
P22   verAplic           E    P17 C     1-1 1-20 Versão do aplicativo do autor do evento.
P23   gCredPresOper      G    P17      1-990      Informações de crédito presumido a ser estornado por item
P24   nItem              A    P23 N     1-1   1-3 Corresponde ao atributo “nItem” do elemento “det” do documento referenciado.
P25   vCredPresIBS       E    P23 N     1-1 13v2 Valor do Crédito Presumido de IBS a ser estornado
P26   vCredPresCBS       E    P23 N     1-1 13v2 Valor do Crédito Presumido de CBS a ser estornado

2.11.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.11.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

#         Regra de Validação                                                                     Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                   Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                            autorização
P24-05    Atributo “nItem” duplicado                                                             Obrig. 215 Rejeição: Falha no esquema XML
                                                                                                            Observação: Validação realizada pelo Schema XML

#        Regra de Validação                                                                          Aplic. Msg Descrição Erro
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-05 Acesso BD de NF-e (Chave: Chave de Acesso):                                                  Obrig. 574 Rejeição: Autor do evento diverge do emitente da NF-e
           - Se tpAutor=”1-Empresa Emitente”:
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Emitente da NF-e
         Observação: No caso de Nota Fiscal Avulsa (NFA) com CNPJ da SEFAZ na Chave de
             Acesso deve ser considerado o CNPJ ou CPF do Emitente.
2P21-10    - Se tpAutor=”2-Empresa Destinatário”:                                                    Obrig. 575 Rejeição: Autor do evento diverge do destinatário da NF-e
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Destinatário da NF-e
2P21-30    - Se a NF-e for de saída (tpNF=”1-Saída”):                                                Obrig. 1347 Rejeição: Autor do evento incompatível com a operação
              - Tipo do Autor do Evento difere de “2-Destinatário” (tpAutor <> 2)
2P21-40    - Se a NF-e for de Entrada (tpNF=”0-Entrada”):                                            Obrig. 1347 Rejeição: Autor do evento incompatível com a operação
              - Tipo do Autor do Evento difere de “1-Emitente” (tpAutor <> 1)

2.12. Evento: Solicitação de Estorno de Crédito presumido apropriado via evento
Função: Evento a ser gerado pelo destinatário da NF-e em relação às notas fiscais de aquisição de emissão de terceiros e que tenham evento de
  solicitação de apropriação de crédito presumido, ou pelo emitente da NF-e em relação às notas fiscais de aquisição emitidas pelo próprio adquirente
  e que lhe gerem o direito à apropriação de crédito presumido. Evento incremental, não passível de cancelamento.
Autor do Evento: Emitente (se tpNF=”0-Entrada”) ou Destinatário (se tpNF=”1-Saída”) da NF-e
Modelo: NF-e modelo 55
Código do Tipo de Evento: 211118
Observação: Evento incremental, não passível de cancelamento.

2.12.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e211118_v1.00.xsd
#     Campo            Ele   Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento         G    P06       1-1       Detalhes do Evento
P18   versao            A    P17 N     1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento        E    P17 C     1-1   65 Descrição do evento: "Solicitação de Estorno de Crédito presumido apropriado via evento"
P20   cOrgaoAutor       E    P17 N     1-1    2 Código da UF do autor do Evento
P21   tpAutor           E    P17 N     1-1    1 Informar 1=Empresa Emitente ou 2=Empresa destinatária.
                                                 Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros
                                                 Órgãos.

#   Campo               Ele Pai Tipo Ocor. Tam. Descrição/Observação
P22 verAplic             E P17 C      1-1 1-20 Versão do aplicativo do autor do evento.
P23 idEvento             E P17 C      1-1   54 Identificador do evento a ser estornado, formado por “ID” + tpEvento + Chave da NF-e + nSeqEvento.
                                                Observação 1: a chave de acesso informada no idEvento deve ser igual a chave de acesso da NF-e.
                                                Observação 2: tpEvento informado no idEvento deve ser “211110” e o Evento deve existir.
P24   gCredPresOper      G P17       1-990      Informações de crédito presumido a ser estornado por item
P25   nItem              A P24 N      1-1   1-3 Corresponde ao atributo “nItem” do elemento “det” do documento referenciado.
P26   vCredPresIBS       E P24 N      1-1 13v2 Valor do Crédito Presumido de IBS a ser estornado
P27   vCredPresCBS       E P24 N      1-1 13v2 Valor do Crédito Presumido de CBS a ser estornado

2.12.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.12.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

#         Regra de Validação                                                                        Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                      Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                                autorização
P23-10    Chave de acesso informada no idEvento (id: P23) difere da chave de acesso da NF-e         Obrig. 1350 Rejeição: Chave de Acesso do idEvento difere da Chave de
                                                                                                                Acesso da NF-e
P23-20    Tipo do Evento informado no idEvento (id: P23) difere de 211110                           Obrig. 1351 Rejeição: Tipo de Evento do idEvento não permitido
P25-05    Atributo “nItem” duplicado                                                                Obrig. 215 Rejeição: Falha no esquema XML
                                                                                                                Observação: Validação realizada pelo Schema XML
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-05 Acesso BD de NF-e (Chave: Chave de Acesso):                                                  Obrig. 574 Rejeição: Autor do evento diverge do emitente da NF-e
           - Se tpAutor=”1-Empresa Emitente”:
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Emitente da NF-e
         Observação: No caso de Nota Fiscal Avulsa (NFA) com CNPJ da SEFAZ na Chave de
             Acesso deve ser considerado o CNPJ ou CPF do Emitente.
2P21-10    - Se tpAutor=2-Empresa Destinatário:                                                      Obrig. 575 Rejeição: Autor do evento diverge do destinatário da NF-e
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Destinatário da NF-e
2P21-30    - Se a NF-e for de saída (tpNF=”1-Saída”):                                                Obrig. 1347 Rejeição: Autor do evento incompatível com a operação
              - Tipo do Autor do Evento difere de “2-Destinatário” (tpAutor <> 2)
2P21-40    - Se a NF-e for de Entrada (tpNF=”0-Entrada”):                                            Obrig. 1347 Rejeição: Autor do evento incompatível com a operação
              - Tipo do Autor do Evento difere de “1-Emitente” (tpAutor <> 1)

#        Regra de Validação                                                                        Aplic. Msg Descrição Erro
*** Banco de Dados: Evento
3P23-10 Acesso BD de Eventos (Chave: Chave de Acesso, idEvento.tpEvento, idEvento.nSeqEvento):     Obrig. 1352 Rejeição: Evento informado não existe ou está cancelado
           - Evento informado no idEvento inexistente ou cancelado

2.13. Evento: Solicitação de Apropriação de Crédito de CBS relativo a bens recebidos em devolução de
    vendas anteriores a janeiro/2027
Função: Evento a ser gerado pelo fornecedor para apropriação de crédito de CBS relativo a bens recebidos em devolução a partir de 1º de janeiro
  março de 2027, de vendas realizadas anteriormente à referida data, correspondente ao valor das contribuições do PIS e da COFINS que tenham
  incidido sobre as respectivas operações. Legislação: art. 379 da LCP 214/25.
Modelo: NF-e modelo 55
Autor do Evento: Emitente (se tpNF=”0-Entrada”) ou Destinatário (se tpNF=”1-Saída”) da NF-e
Código do Tipo de Evento: 211122
Observação: Evento não é incremental, passível de cancelamento. Só pode haver um evento ativo deste tipo. A autorização deste evento é efetuada
  no Ambiente Nacional da NF-e. As URLs de produção e homologação podem ser encontradas no Portal Nacional da NF-e
  (www.nfe.fazenda.gov.br), na aba “Serviços”, opção “Relação de Serviços Web”.

2.13.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e211122_v1.00.xsd
#     Campo          Ele    Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento       G     P06       1-1    - Detalhes do Evento
P18   versao          A     P17 N     1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento      E     P17 C     1-1   119 Descrição do evento: "Solicitação de Apropriação de Crédito de CBS relativo a bens recebidos em devolução de vendas
                                                anteriores a janeiro/2027"
P20 cOrgaoAutor       E     P17 N     1-1    2 Código da UF do autor do Evento
P21 tpAutor           E     P17 N     1-1    1 Informar 1=Empresa Emitente ou 2=Empresa destinatária.
                                                Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros Órgãos.
P22   verAplic        E     P17 C     1-1 1-20 Versão do aplicativo do autor do evento.
P23   gCreditoCBS     G     P17      1-990      Informações de crédito de CBS
P24   nItem           A     P23 N     1-1   1-3 Corresponde ao atributo “nItem” do elemento “det”
P25   vCredCBS        E     P23 N     1-1 13v2 Valor da solicitação de crédito a ser apropriado de CBS, correspondente ao valor das contribuições PIS/COFINS que tenham
                                                incidido sobre o respectivo item sendo objeto de devolução

2.13.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.13.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

   #    Regra de Validação                                                                             Aplic. Msg Descrição Erro
 P12-10 Modelo DFe = 65-NFCe                                                                           Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                                   autorização
 P23-10 Se tipo do evento igual a 211122:                                                              Obrig. 1355 Rejeição: Ambiente de Autorização difere de Ambiente
          - Ambiente difere de Ambiente Nacional                                                                   Nacional
 P24-05 Atributo “nItem” duplicado                                                                     Obrig. 215 Rejeição: Falha no esquema XML
                                                                                                                   Observação: Validação realizada pelo Schema XML
*** Banco de Dados: NF-e
2P21-05 Acesso BD de NF-e (Chave: Chave de Acesso):                                                    Obrig.   574 Rejeição: Autor do evento diverge do emitente da NF-e
           - Se tpAutor=”1-Empresa Emitente”:
             - CNPJ/CPF do Autor diverge do CNPJ/CPF do Emitente da NF-e
         Observação: No caso de Nota Fiscal Avulsa (NFA) com CNPJ da SEFAZ na Chave de Acesso
             deve ser considerado o CNPJ ou CPF do Emitente.
2P21-10    - Se tpAutor=2-Empresa Destinatário:                                                        Obrig.   575 Rejeição: Autor do evento diverge do destinatário da NF-e
             - CNPJ/CPF do Autor diverge do CNPJ/CPF do Destinatário da NF-e
2P21-30    - Se a NF-e for de saída (tpNF=”1-Saída”):                                                  Obrig. 1347 Rejeição: Autor do evento incompatível com a operação
             - Tipo do Autor do Evento difere de “2-Destinatário” (tpAutor <> 2)
2P21-40    - Se a NF-e for de Entrada (tpNF=”0-Entrada”):                                              Obrig. 1347 Rejeição: Autor do evento incompatível com a operação
             - Tipo do Autor do Evento difere de “1-Emitente” (tpAutor <> 1)
2P21-50    - Tipo da NF-e difere de:                                                                   Obrig. 1353 Rejeição: Evento incompatível com o tipo da NF-e
             * finNFe=”4-Devolução”
             * finNFe=”5-Nota de Crédito” do tipo tpNFCredito=”03-Retorno por recusa total”
             * finNFe=”5-Nota de Crédito” do tipo tpNFCredito=”06-Retorno por recusa parcial”
             * finNFe=”6-Nota de Débito” do tipo tpNFDebito=”09-Retorno por recusa parcial”
2P21-60 Data de emissão da NF-e superior a 5 anos da data atual                                        Obrig. 1360 Rejeição: NF-e emitida há mais de 5 anos
2P21-70 Ano-mês de emissão da NF-e/NFC-e referenciada na Nota de Devolução/Recusa maior ou igual       Obrig. 1361 Rejeição: Nota referenciada na nota de devolução/recusa
         a 2027 03/2027                                                                                            não é anterior a março de 2027
*** Banco de Dados: Evento
3P15-10 Acesso BD de Eventos (Chave: Chave de Acesso, tpEvento):                                       Obrig.   825 Rejeição: Não permitido mais de um Evento deste tipo para
           - Existe outro Evento (não cancelado) de “211122-Solicitação de Apropriação de Crédito de                a NF-e
             CBS relativo a bens recebidos em devolução de vendas anteriores a janeiro/2027” para a
             NF-e.
         Observação: Se existirem Eventos anteriores, eles devem estar cancelados (deve existir
             também o Evento 110001 para cada evento anterior).

2.14. Evento: Perecimento, perda, roubo ou furto durante o transporte contratado pelo adquirente
Função: Permitir ao adquirente informar quando uma aquisição for objeto de roubo, perda, furto ou perecimento. O evento atual está relacionado aos
  bens que foram objeto de perecimento, perda, roubo ou furto em trânsito, em fornecimentos com frete FOB.
Modelo: NF-e modelo 55
Autor do Evento: Destinatário da NF-e em notas de saída
Código do Tipo de Evento: 211124
Observação: Evento incremental, passível de cancelamento.

2.14.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e211124_v1.00.xsd
#     Campo                 Ele   Pai Tipo Ocor.  Tam. Descrição/Observação
P17   detEvento              G    P06       1-1         Detalhes do Evento
P18   versao                 A    P17 N     1-1    2v2 Versão do leiaute do evento (P16)
P19   descEvento             E    P17 C     1-1    82 Descrição do evento: “Perecimento, perda, roubo ou furto durante o transporte contratado pelo adquirente"
P20   cOrgaoAutor            E    P17 N     1-1     2   Código da UF do autor do Evento
P21   tpAutor                E    P17 N     1-1     1   Informar 2=Empresa destinatária.
                                                        Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros
                                                        Órgãos.
P22 verAplic                E     P17   C    1-1  1-20 Versão do aplicativo do autor do evento.
P22a dPerda                 E     P17   D    1-1   10 Data da ocorrência do perecimento, perda, roubo ou furto. Formato: “AAAA-MM-DD”.
P23 gPerecimento            G     P17       1-990       Informações por item da Nota de Aquisição
P24 nItem                   A     P23   N    1-1   1-3 Corresponde ao atributo “nItem” do elemento “det” do documento referenciado.
P25 vIBS                    E     P23   N    1-1  13v2 Valor do IBS na Nota de Aquisição correspondente à quantidade que foi objeto de roubo, perda, furto ou perecimento
P26 vCBS                    E     P23   N    1-1  13v2 Valor da CBS na Nota de Aquisição correspondente à quantidade que foi objeto de roubo, perda, furto ou perecimento
P27 gControleEstoque        G     P23        1-1        Informações de quantidade de estoque influenciadas pelo evento
P28 qPerecimento            E     P27   N    1-1 11v0-4 Informar a quantidade que foi objeto de roubo, perda, furto ou perecimento
P29 uPerecimento            E     P27   C    1-1   1-6 Informar a unidade relativa ao campo qPerecimento

2.14.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.14.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

   #      Regra de Validação                                                                          Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                        Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                                 autorização
P24-05    Atributo “nItem” duplicado                                                                  Obrig. 215 Rejeição: Falha no esquema XML
                                                                                                                 Observação: Validação realizada pelo Schema XML
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-10 Acesso BD de NF-e (Chave: Chave de Acesso):                                                   Obrig. 575 Rejeição: Autor do evento diverge do destinatário da NF-e
           - Se tpAutor=2-Empresa Destinatário:
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Destinatário da NF-e

2.15. Evento: Aceite de débito na apuração por emissão de nota de crédito
Função: Permitir ao destinatário da Nota de Crédito informar se concorda com os valores que serão lançados a débito na apuração assistida de IBS
  e CBS. Evento exigido para Nota de Crédito do tipo “01-Multa e Juros” e “04-Redução de valores ou quantidades”.
Modelo: NF-e modelo 55
Autor do Evento: Destinatário da NF-e
Código do Tipo de Evento: 211128
Observação: Evento substitutivo, não passível de cancelamento.

2.15.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e211128_v1.00.xsd
#     Campo         Ele     Pai Tipo Ocor.   Tam. Descrição/Observação
P17   detEvento      G      P06      1-1          Detalhes do Evento
P18   versao         A      P17 N 1-1         2v2 Versão do leiaute do evento (P16)
P19   descEvento     E      P17 C 1-1         59 Descrição do evento: "Aceite de débito na apuração por emissão de nota de crédito"
P20   cOrgaoAutor    E      P17 N 1-1          2 Código da UF do autor do Evento
P21   tpAutor        E      P17 N 1-1          1 Informar 2=Empresa destinatária.
                                                  Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros Órgãos.
P22 verAplic         E      P17   C    1-1   1-20 Versão do aplicativo do autor do evento.

#   Campo           Ele Pai Tipo Ocor.     Tam. Descrição/Observação
P23 indAceitacao     E P17 N 1-1            1 Indicador de concordância com os valores da nota de crédito que lançou IBS e CBS na apuração assistida.
                                                Valores: 0=Não aceite; 1=Aceite.

2.15.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.15.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

#         Regra de Validação                                                                          Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                        Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                                 autorização
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P12-10 Acesso BD de NF-e (Chave: Chave de Acesso):                                                     Obrig. 1353 Rejeição: Evento incompatível com o tipo da NF-e
           - Finalidade da NF-e difere de:
              * Nota de Crédito do tipo “01-Multa e Juros” (tag: tpNFCredito <> 01)
              * Nota de Crédito do tipo “04-Redução de valores ou quantidades” (tag: tpNFCredito <> 04)
2P21-10    - Se tpAutor=”2-Empresa Destinatário”:                                                       Obrig. 575 Rejeição: Autor do evento diverge do destinatário da NF-e
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Destinatário da NF-e

2.16. Evento: Imobilização de Item
Função: Evento a ser gerado pelo adquirente de bem, quando este for integrado ao seu ativo imobilizado, a fim de viabilizar a adequada identificação,
  pelos sistemas da administração tributária, de prazo-limite para apreciação de eventuais pedidos de ressarcimento do respectivo crédito, nos termos
  do art. 40, I da LC 214/2025.
Modelo: NF-e modelo 55
Autor do Evento: Destinatário da NF-e (Adquirente)
Código do Tipo de Evento: 211130
Observação: Evento incremental, passível de cancelamento.

2.16.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e211130_v1.00.xsd
#     Campo                 Ele   Pai Tipo Ocor.  Tam. Descrição/Observação
P17   detEvento              G    P06       1-1         Detalhes do Evento
P18   versao                 A    P17 N     1-1    2v2 Versão do leiaute do evento (P16)
P19   descEvento             E    P17 C     1-1    20 Descrição do evento: "Imobilização de Item"
P20   cOrgaoAutor            E    P17 N     1-1     2   Código da UF do autor do Evento
P21   tpAutor                E    P17 N     1-1     1   Informar 2=Empresa destinatária.
                                                        Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros
                                                        Órgãos.
P22   verAplic              E     P17   C    1-1  1-20 Versão do aplicativo do autor do evento.
P23   gImobilizacao         G     P17       1-990       Informações de itens integrados ao ativo imobilizado
P24   nItem                 A     P23   N    1-1   1-3 Corresponde ao atributo “nItem” do elemento “det” do documento referenciado.
P25   vIBS                  E     P23   N    1-1  13v2 Valor do IBS relativo à imobilização
P26   vCBS                  E     P23   N    1-1  13v2 Valor da CBS relativo à imobilização
P27   gControleEstoque      G     P23        1-1        Informações de quantidade de estoque influenciadas pelo evento
P28   qImobilizado          E     P27   N    1-1 11v0-4 Informar a quantidade do item a ser imobilizado
P29   uImobilizado          E     P27   C    1-1  1 - 6 Informar a unidade relativa ao campo qImobilizado

2.16.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.16.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

#         Regra de Validação                                                                   Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                 Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                          autorização
P24-05    Atributo “nItem” duplicado                                                           Obrig. 215 Rejeição: Falha no esquema XML
                                                                                                          Observação: Validação realizada pelo Schema XML

#        Regra de Validação                                                                       Aplic. Msg Descrição Erro
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-10 Acesso BD de NF-e (Chave: Chave de Acesso):                                               Obrig. 575 Rejeição: Autor do evento diverge do destinatário da NF-e
           - Se tpAutor=”2-Empresa Destinatário”:
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Destinatário da NF-e

2.17. Evento: Aceite de crédito na apuração por emissão de nota de débito
Função: Permitir ao fornecedor (destinatário da NF-e de débito) informar se concorda com os valores, constantes em nota de débito emitida pelo
  adquirente, que serão lançados a crédito na apuração assistida de IBS e CBS do fornecedor.
Modelo: NF-e modelo 55
Autor do Evento: Destinatário da NF-e
Código do Tipo de Evento: 211134
Observação: Evento substitutivo, não passível de cancelamento. Exigido para nota de débito do tipo “09-Retorno por recusa parcial na entrega”.

2.17.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e211134_v1.00.xsd
#     Campo         Ele     Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento      G      P06       1-1       Detalhes do Evento
P18   versao         A      P17 N     1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento     E      P17 C     1-1   59 Descrição do evento: "Aceite de crédito na apuração por emissão de nota de débito"
P20   cOrgaoAutor    E      P17 N     1-1    2 Código da UF do autor do Evento
P21   tpAutor        E      P17 N     1-1    1 Informar 2=Empresa destinatária.
                                                Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros Órgãos.
P22 verAplic         E      P17 C     1-1 1-20 Versão do aplicativo do autor do evento.
P23 indAceitacao     E      P17 N     1-1    1 Indicador de concordância com os valores da nota de débito que lançou IBS e CBS na apuração assistida.
                                                Valores: 0=Não aceite; 1=Aceite.

2.17.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.17.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

#         Regra de Validação                                                                        Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                      Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                               autorização
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P12-10 Acesso BD de NF-e (Chave: Chave de Acesso):                                                  Obrig. 1353 Rejeição: Evento incompatível com o tipo da NF-e
           - Finalidade da NF-e difere de:
              * Nota de Débito do tipo “09-Retorno por recusa parcial” (tag: tpNFDebito <> 09)
2P21-10    - Se tpAutor=”2-Empresa Destinatário”:                                                    Obrig. 575 Rejeição: Autor do evento diverge do destinatário da NF-e
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Destinatário da NF-e

2.18. Evento: Solicitação de Apropriação de Crédito de Combustível
Função: Evento a ser gerado pelo adquirente de combustível listado no art. 172 da LC 214/2025 e que pertença à cadeia de produção, distribuição e
  varejo desses combustíveis, para solicitar a apropriação de crédito referente à parcela que for consumida em sua atividade comercial, observada a
  exceção do art. 180 da LC 214/2025.
Modelo: NF-e modelo 55
Autor do Evento: Destinatário da NF-e (Adquirente de combustível que faça parte da cadeia produtiva de combustíveis)
Código do Tipo de Evento: 211140
Observação: Evento incremental, não passível de cancelamento. Em caso de erro no preenchimento, emitir evento 211144 - Solicitação de Estorno
  de Apropriação de Crédito de Combustível.

2.18.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e211140_v1.00.xsd
#     Campo                 Ele   Pai Tipo Ocor.   Tam. Descrição/Observação
P17   detEvento              G    P06       1-1      -  Detalhes do Evento
P18   versao                 A    P17 N     1-1     2v2 Versão do leiaute do evento (P16)
P19   descEvento             E    P17 C     1-1     52  Descrição do evento: "Solicitação de Apropriação de Crédito de Combustível"
P20   cOrgaoAutor            E    P17 N     1-1      2  Código da UF do autor do Evento
P21   tpAutor                E    P17 N     1-1      1  Informar 2=Empresa destinatária.
                                                        Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros
                                                        Órgãos.
P22   verAplic              E     P17   C    1-1  1-20 Versão do aplicativo do autor do evento.
P23   gConsumoComb          G     P17       1-990       Informações de consumo de combustíveis
P24   nItem                 A     P23   N    1-1   1-3 Corresponde ao atributo “nItem” do elemento “det” do documento referenciado.
P25   vIBS                  E     P23   N    1-1  13v2 Valor do IBS relativo ao consumo de combustível na nota de aquisição
P26   vCBS                  E     P23   N    1-1  13v2 Valor da CBS relativo ao consumo de combustível na nota de aquisição
P27   gControleEstoque      G     P23        1-1        Informações de quantidade por item
P28   qComb                 E     P27   N    1-1 11v0-4 Informar a quantidade de consumo do item
P29   uComb                 E     P27   C    1-1   1-6 Informar a unidade relativa ao campo qComb

2.18.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.18.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

   #                                          Regra de Validação                                    Aplic. Msg                        Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                      Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                                autorização
P24-05    Atributo “nItem” duplicado                                                                Obrig. 215 Rejeição: Falha no esquema XML
                                                                                                                Observação: Validação realizada pelo Schema XML
P25-10   Se ano da data do Evento (tag: dhEvento) for menor que 2029:                               Obrig. 1357 Rejeição: Valor do IBS maior que zero em ano anterior a
           - Valor do IBS (vIBS) maior que zero                                                                 2029
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-10 Acesso BD de NF-e (Chave: Chave de Acesso):                                                  Obrig. 575 Rejeição: Autor do evento diverge do destinatário da NF-e
           - Se tpAutor=2-Empresa Destinatário:
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Destinatário da NF-e

2.19. Evento: Solicitação de Estorno de Apropriação de Crédito de Combustível
Função: Permitir ao adquirente informar quando uma aquisição relacionada a combustível monofásico tiver o crédito apropriado indevidamente, de
  forma a estornar o crédito a pedido do adquirente por meio deste evento.
Modelo: NF-e modelo 55
Autor do Evento: Destinatário da NF-e
Código do Tipo de Evento: 211144
Observação: Evento incremental, não passível de cancelamento.

2.19.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e211144_v1.00.xsd
#     Campo                 Ele   Pai   Tipo Ocor.   Tam.Descrição/Observação
P17   detEvento              G    P06         1-1      - Detalhes do Evento
P18   versao                 A    P17    N    1-1     2v2Versão do leiaute do evento (P16)
P19   descEvento             E    P17    C    1-1     60 Descrição do evento: "Solicitação de Estorno de Apropriação de Crédito de Combustível"
P20   cOrgaoAutor            E    P17    N    1-1      2 Código da UF do autor do Evento
P21   tpAutor                E    P17    N    1-1      1 Informar 2=Empresa destinatária.
                                                         Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros
                                                         Órgãos.
P22   verAplic              E     P17    C    1-1  1-20 Versão do aplicativo do autor do evento.
P23   idEvento              E     P17    C    1-1   54 Identificador do evento a ser estornado, formado por “ID” + tpEvento + Chave da NF-e + nSeqEvento.
                                                         Observação 1: a chave de acesso informada no idEvento deve ser igual a chave de acesso da NF-e.
                                                         Observação 2: tpEvento informado no idEvento deve ser “211140” e o Evento deve existir.
P24   gConsumoComb          G     P17        1-990       Informações de estorno de crédito de combustíveis
P25   nItem                 A     P24    N    1-1   1-3 Corresponde ao atributo “nItem” do elemento “det” do documento referenciado.
P26   vIBS                  E     P24    N    1-1  13v2 Valor do IBS relativo ao estorno de combustível na nota de aquisição
P27   vCBS                  E     P24    N    1-1  13v2 Valor da CBS relativo ao estorno de combustível na nota de aquisição
P28   gControleEstoque      G     P24         1-1        Informações de quantidade por item
P29   qComb                 E     P28    N    1-1 11v0-4 Informar a quantidade estornada do item
P30   uComb                 E     P28    C    1-1   1-6 Informar a unidade relativa ao campo qComb

2.19.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.19.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

   #                                        Regra de Validação                                Aplic. Msg                             Descrição Erro
P12-10      Modelo DFe = 65-NFCe                                                              Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de autorização
P23-10      Chave de acesso informada no idEvento (id: P23) difere da chave de acesso da NF-e Obrig. 1350 Rejeição: Chave de Acesso do idEvento difere da Chave de Acesso da
                                                                                                          NF-e
P23-20 Tipo do Evento informado no idEvento (id: P23) difere de 211140                        Obrig. 1351 Rejeição: Tipo de Evento do idEvento não permitido
P25-05 Atributo “nItem” duplicado                                                             Obrig. 215 Rejeição: Falha no esquema XML
                                                                                                          Observação: Validação realizada pelo Schema XML
P25-10 Se ano da data do Evento (tag: dhEvento) for menor que 2029:                           Obrig. 1357 Rejeição: Valor do IBS maior que zero em ano anterior a 2029
              - Valor do IBS (vIBS) maior que zero
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de Emissão
    inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-10 Acesso BD de NF-e (Chave: Chave de Acesso):                                           Obrig. 575 Rejeição: Autor do evento diverge do destinatário da NF-e
              - Se tpAutor=2-Empresa Destinatário:
                - CNPJ/CPF do Autor diverge do CNPJ/CPF do Destinatário da NF-e
*** Banco de Dados: Evento
3P23-10 Acesso BD de Eventos (Chave: Chave de Acesso, idEvento.tpEvento,                      Obrig. 1352 Rejeição: Evento informado não existe ou está cancelado
            idEvento.nSeqEvento):
              - Evento informado no idEvento inexistente ou cancelado

2.20. Evento: Solicitação de Apropriação de Crédito para bens e serviços que dependem de atividade do
    adquirente
Função: Evento a ser gerado pelo adquirente para apropriação de crédito de bens e serviços que dependam da sua atividade.
Modelo: NF-e modelo 55/65
Autor do Evento: Destinatário da NF-e (adquirente).
Código do Tipo de Evento: 211150
Observação: Evento incremental, não passível de cancelamento.

2.20.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e211150_v1.00.xsd
#        Campo         Ele   Pai Tipo Ocor. Tam. Descrição/Observação
P17      detEvento      G    P06       1-1       Detalhes do Evento
P18      versao         A    P17 N     1-1   2v2 Versão do leiaute do evento (P16)
P19      descEvento     E    P17 C     1-1   98 Descrição do evento: "Solicitação de Apropriação de Crédito para bens e serviços que dependem de atividade do adquirente"
P20      cOrgaoAutor    E    P17 N     1-1    2 Código da UF do autor do Evento
P21      tpAutor        E    P17 N     1-1    1 Informar 2=Empresa destinatária.
                                                 Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros
                                                 Órgãos.
P22      verAplic       E    P17 C     1-1  1-20 Versão do aplicativo do autor do evento.
P23      gCredito       G    P17      1-990      Informações de crédito
P24      nItem          A    P23 N     1-1   1-3 Corresponde ao atributo “nItem” do elemento “det” do documento referenciado.
P25      vCredIBS       E    P23 N     1-1 13v2 Valor da solicitação de crédito a ser apropriado de IBS
P26      vCredCBS       E    P23 N     1-1 13v2 Valor da solicitação de crédito a ser apropriado de CBS

2.20.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.20.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

   #       Regra de Validação                                                                         Aplic. Msg Descrição Erro
P24-05     Atributo “nItem” duplicado                                                                 Obrig. 215 Rejeição: Falha no esquema XML
                                                                                                                 Observação: Validação realizada pelo Schema XML
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-10 Acesso BD de NF-e (Chave: Chave de Acesso):                                                   Obrig. 575 Rejeição: Autor do evento diverge do destinatário da NF-e
           - Se tpAutor=2-Empresa Destinatário:
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Destinatário da NF-e

2.21. Evento: Solicitação de Estorno de Crédito para bens e serviços que dependem de atividade do
    adquirente (apropriado por solicitação)
Função: Permitir ao adquirente informar quando uma aquisição relacionada ao art. 57, I, tiver o crédito apropriado indevidamente, de forma a estornar
  o crédito a pedido do adquirente por meio deste evento.
Modelo: NF-e modelo 55 / NFC-e modelo 65
Autor do Evento: Destinatário da NF-e (adquirente).
Código do Tipo de Evento: 211154
Observação: Evento incremental, não passível de cancelamento.

2.21.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e211154_v1.00.xsd
#     Campo         Ele     Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento      G      P06       1-1       Detalhes do Evento
P18   versao         A      P17  N    1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento     E      P17  C    1-1   124 Descrição do evento: "Solicitação de Estorno de Crédito para bens e serviços que dependem de atividade do adquirente (apro-
                                                priado por solicitação)"
P20 cOrgaoAutor      E      P17  N    1-1     2 Código da UF do autor do Evento
P21 tpAutor          E      P17  N    1-1     1 Informar 2=Empresa destinatária.
                                                Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros Órgãos.
P22 verAplic         E      P17  C    1-1 1-20 Versão do aplicativo do autor do evento.
P23 idEvento         E      P17  C    1-1    54 Identificador do evento a ser estornado, formado por “ID” + tpEvento + Chave da NF-e + nSeqEvento.
                                                Observação 1: a chave de acesso informada no idEvento deve ser igual a chave de acesso da NF-e.
                                                Observação 2: tpEvento informado no idEvento deve ser “211150” e o Evento deve existir.
P24   gCredito       G      P17      1-990      Informações de estorno de crédito
P25   nItem          A      P24  N    1-1   1-3 Corresponde ao atributo “nItem” do elemento “det” do documento referenciado.
P26   vCredIBS       E      P24  N    1-1 13v2 Valor da solicitação de crédito a ser estornado de IBS
P27   vCredCBS       E      P24  N    1-1 13v2 Valor da solicitação de crédito a ser estornado de CBS

2.21.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.21.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

   #      Regra de Validação                                                                          Aplic. Msg Descrição Erro
P23-10    Chave de acesso informada no idEvento (id: P23) difere da chave de acesso da NF-e           Obrig. 1350 Rejeição: Chave de Acesso do idEvento difere da Chave de
                                                                                                                  Acesso da NF-e
P23-20    Tipo do Evento informado no idEvento (id: P23) difere de 211150                             Obrig. 1351 Rejeição: Tipo de Evento do idEvento não permitido
P25-05    Atributo “nItem” duplicado                                                                  Obrig. 215 Rejeição: Falha no esquema XML
                                                                                                                  Observação: Validação realizada pelo Schema XML
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-10 Acesso BD de NF-e (Chave: Chave de Acesso):                                                   Obrig. 575 Rejeição: Autor do evento diverge do destinatário da NF-e
           - Se tpAutor=2-Empresa Destinatário:
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Destinatário da NF-e
*** Banco de Dados: Evento
3P23-10 Acesso BD de Eventos (Chave: Chave de Acesso, idEvento.tpEvento, idEvento.nSeqEvento):        Obrig. 1352 Rejeição: Evento informado não existe ou está cancelado
           - Evento informado no idEvento inexistente ou cancelado

2.22. Evento: Solicitação de Estorno de Crédito para bens e serviços que dependem de atividade do
    adquirente (apropriado automaticamente)
Função: Permitir ao adquirente informar quando uma aquisição relacionada ao art. 57, I, tiver o crédito apropriado indevidamente, de forma a estornar
  o crédito a pedido do adquirente por meio deste evento.
Modelo: NF-e modelo 55 / NFC-e modelo 65
Autor do Evento: Destinatário da NF-e (adquirente).
Código do Tipo de Evento: 211158
Observação: Evento incremental, passível de cancelamento.

2.22.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e211158_v1.00.xsd
#     Campo         Ele   Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento      G    P06       1-1       Detalhes do Evento
P18   versao         A    P17 N     1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento     E    P17 C     1-1   123 Descrição do evento: "Solicitação de Estorno de Crédito para bens e serviços que dependem de atividade do adquirente (apropriado
                                              automaticamente)"
P20 cOrgaoAutor      E    P17 N     1-1    2 Código da UF do autor do Evento
P21 tpAutor          E    P17 N     1-1    1 Informar 2=Empresa destinatária.
                                              Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros Órgãos.
P22   verAplic       E    P17 C     1-1 1-20 Versão do aplicativo do autor do evento.
P23   gCredito       G    P17      1-990      Informações de estorno de crédito
P24   nItem          A    P23 N     1-1   1-3 Corresponde ao atributo “nItem” do elemento “det” do documento referenciado.
P25   vCredIBS       E    P23 N     1-1 13v2 Valor da solicitação de crédito a ser estornado de IBS
P26   vCredCBS       E    P23 N     1-1 13v2 Valor da solicitação de crédito a ser estornado de CBS

2.22.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.22.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

   #      Regra de Validação                                                                            Aplic. Msg Descrição Erro
P24-05    Atributo “nItem” duplicado                                                                    Obrig. 215 Rejeição: Falha no esquema XML
                                                                                                                   Observação: Validação realizada pelo Schema XML
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-10 Acesso BD de NF-e (Chave: Chave de Acesso):                                                   Obrig. 575 Rejeição: Autor do evento diverge do destinatário da NF-e
           - Se tpAutor=2-Empresa Destinatário:
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Destinatário da NF-e

2.23. Evento: Declaração de IBS incidente sobre entrada de bem em área incentivada
Função: Permitir ao adquirente informar o IBS incidente sobre a entrada de bem em área incentivada, nos termos do art. 446 da LC 214/25, quando
  tiverem sido beneficiados com alíquota zero.

Modelo: NF-e modelo 55
Autor do Evento: Destinatário da NF-e (adquirente).
Código do Tipo de Evento: 211170
Observação: Evento incremental, passível de cancelamento.

2.23.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e211170_v1.00.xsd
#     Campo                 Ele   Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento              G    P06       1-1       Detalhes do Evento
P18   versao                 A    P17  N    1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento             E    P17  C    1-1   68 Descrição do evento: "Declaração de IBS incidente sobre entrada de bem em área incentivada"
P20   cOrgaoAutor            E    P17  N    1-1    2 Código da UF do autor do Evento
P21   tpAutor                E    P17  N    1-1    1 Informar 2=Empresa Destinatário
P22   verAplic               E    P17  C    1-1  1-20 Versão do aplicativo do autor do evento.
P23   indInternalizacao      E    P17  N    1-1    1 Indicador de internalização em área incentivada.
                                                      Informar 0=Não internalizado
P24   gTribIBS              G     P17   -  1-990   -  Grupo de Informações de itens com IBS incidente sobre a entrada de bem em área incentivada
                                                      Observação 1: Preencher apenas com os itens que foram tributados com alíquota zero na nota referenciada.
                                                      Observação 2: O IBS será cobrado mediante aplicação de alíquota correspondente a 70% (setenta por cento) da alíquota
                                                          que incidiria na respectiva operação caso não houvesse a redução a zero estabelecida pelo art. 445 desta Lei Comple-
                                                          mentar.
P25   nItem                 A     P24  N    1-1   1-3 Corresponde ao atributo “nItem” do elemento “det” do documento referenciado.
P26   vBC                   E     P24  N    1-1 13v2 Base de cálculo do IBS
P27   CST                   E     P24  N    1-1    3 Código de Situação Tributária do IBS
P28   cClassTrib            E     P24  N    1-1    6 Código de Classificação Tributária do IBS
P29   pAliqEfetIBSUF        E     P24  N    1-1 3v2-4 Valor da alíquota efetiva do IBS da UF (em percentual), já ajustada com os 70% do inciso I do § 1º do Art. 446
P30   vTribIBSUF            E     P24  N    1-1 13v2 Valor do Tributo do IBS da UF.
                                                      Observação: Valor que será lançado na Apuração.
P31   pAliqEfetIBSMun       E     P24  N    1-1 3v2-4 Valor da alíquota efetiva do IBS do Município (em percentual), já ajustada com os 70% do inciso I do § 1º do Art. 446
P32   vTribIBSMun           E     P24  N    1-1 13v2 Valor do Tributo do IBS do Município
                                                      Observação: Valor que será lançado na Apuração.

2.23.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.23.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

   #      Regra de Validação                                                                       Aplic. Msg Descrição Erro
P01-01    Se ano da data do Evento (tag: dhEvento) for menor que 2029:                             Obrig. 1354 Rejeição: Evento não disponível
            - Este Evento só pode ser utilizado em Produção a partir de 2029
          Exceção: não se aplica em Homologação.
P25-05    Atributo “nItem” duplicado                                                               Obrig.   215 Rejeição: Falha no esquema XML
                                                                                                                Observação: Validação realizada pelo Schema XML
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-10 Se tpAutor=2-Empresa Destinatário:                                                          Obrig. 575 Rejeição: Autor do evento diverge do destinatário da NF-e
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Destinatário da NF-e

2.24. Evento: Percentuais de participação na aquisição de consórcio
Função: Permitir ao consórcio público informar a proporção de participação de cada ente consorciado no financiamento da aquisição, nos termos do
  art. 473, § 5º, da LC 214/2025.
Modelo: NF-e modelo 55
Autor do Evento: Destinatário da NF-e
Código do Tipo de Evento: 211180
Observação: Evento substitutivo, não passível de cancelamento.

2.24.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e211180_v1.00.xsd
#     Campo                 Ele   Pai Tipo     Ocor.   Tam. Descrição/Observação
P17   detEvento              G    P06           1-1         Detalhes do Evento
P18   versao                 A    P17  N        1-1     2v2 Versão do leiaute do evento (P16)
P19   descEvento             E    P17  C        1-1     53 Descrição do evento: "Percentuais de participação na aquisição de consórcio"
P20   cOrgaoAutor            E    P17  N        1-1      2 Código da UF do autor do Evento
P21   tpAutor                E    P17  N        1-1      1 Informar 2=Empresa Destinatária.
                                                            Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros
                                                            Órgãos.

#     Campo                 Ele   Pai Tipo Ocor. Tam. Descrição/Observação
P22   verAplic               E    P17  C     1-1  1-20 Versão do aplicativo do autor do evento.
P23   gPercParticipacao      G    P17      1-6000       Grupo dos percentuais de participação dos entes na aquisição realizada por Consórcio
P24   nOcor                  A    P23  N     1-1   1-4 Número da ocorrência
P25   cUFEnteGov            CE    P23  N     1-1    2 Código IBGE da UF
P26   cMunEnteGov           CE    P23  N     1-1    7 Código IBGE do Município
P27   cUniao                CE    P23  N     1-1    2 Informar 91=União
P28   pParticipacao          E    P23  N     1-1  3v2-4 Percentual de participação do ente na aquisição

2.24.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.24.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

     #   Regra de Validação                                                                      Aplic. Msg Descrição Erro
P12-10 Modelo DFe = 65-NFCe                                                                      Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de autorização
P25-10 Informado mais de uma vez o mesmo código da UF (tag: cUFEnteGov)                          Obrig. 1362 Rejeição: Código IBGE da UF repetido
P26-10 Informado mais de uma vez o mesmo código do Município (tag: cMunEnteGov)                  Obrig. 1363 Rejeição: Código IBGE do Município repetido
P27-10 Informado mais de uma vez o código da União (tag: cUniao)                                 Obrig. 1364 Rejeição: Código da União repetido
P28-10 A soma dos percentuais de participação (tag: pParticipacao) difere de 100                 Obrig. 1365 Rejeição: A soma dos percentuais de participação deve ser 100
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-10 Acesso BD de NF-e (Chave: Chave de Acesso):                                              Obrig. 575 Rejeição: Autor do evento diverge do destinatário da NF-e
           - Se tpAutor=2-Empresa Destinatário:
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Destinatário da NF-e
2P21-20    - Tipo de operação com o ente governamental (tag: tpOperGov) da NF-e difere de:       Obrig. 1353 Rejeição: Evento incompatível com o tipo da NF-e
              * “1-Fornecimento com pagamento posterior” (tag: tpOperGov <> 1)
              * “4-Recebimento do pagamento com fornecimento posterior” (tag: tpOperGov <> 4)

2.25. Evento: Solicitação de Estorno de Crédito (Genérico)
Função: Evento a ser gerado pelo adquirente para estorno de crédito de bens e serviços.
Modelo: NF-e modelo 55
Autor do Evento: Destinatário da NF-e (adquirente).

Código do Tipo de Evento: 211190
Observação: Evento incremental, passível de cancelamento.

2.25.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e211190_v1.00.xsd
#     Campo         Ele   Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento      G    P06       1-1       Detalhes do Evento
P18   versao         A    P17 N     1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento     E    P17 C     1-1   44 Descrição do evento: "Solicitação de Estorno de Crédito (Genérico)"
P20   cOrgaoAutor    E    P17 N     1-1    2 Código da UF do autor do Evento
P21   tpAutor        E    P17 N     1-1    1 Informar 2=Empresa destinatária.
                                              Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros Órgãos.
P22   verAplic       E    P17 C     1-1 1-20 Versão do aplicativo do autor do evento.
P23   gCredito       G    P17      1-990      Informações de crédito
P24   nItem          A    P23 N     1-1   1-3 Corresponde ao atributo “nItem” do elemento “det” do documento referenciado.
P25   vCredIBS       E    P23 N     1-1 13v2 Valor do estorno de crédito de IBS
P26   vCredCBS       E    P23 N     1-1 13v2 Valor do estorno de crédito de CBS
P27   cMotivo        E    P23 N     1-1    1 1=NF-e com valor a maior, sem NF-e de Redução emitida pelo Fornecedor;
                                              2=NF-e emitida com Destinatário errado (CNPJ base errado);
                                              9=Outros.
P28 xMotivo          E    P23 C     1-1 1-500 Descrição do motivo do estorno de crédito

2.25.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.25.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

   #      Regra de Validação                                                           Aplic.   Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                         Obrig.   491 Rejeição: Tipo de Evento inválido para o ambiente de autorização
P24-05    Atributo “nItem” duplicado                                                   Obrig.   215 Rejeição: Falha no esquema XML
                                                                                                    Observação: Validação realizada pelo Schema XML

     #   Regra de Validação                                                              Aplic. Msg Descrição Erro
*** Banco de Dados: NF-e
Observação 1: A NF-e pode não existir se UF da Chave Acesso diverge da Sefaz Autorizadora.
Observação 2: A NF-e pode não existir no caso de Emissão em Contingência (tpEmis = 2, 4 ou 5), desde que a Chave de Acesso da NF-e referenciada tenha o Ano-Mês de
    Emissão inferior a 1 mês da data atual ou desde que exista o EPEC.
2P21-10 Acesso BD de NF-e (Chave: Chave de Acesso):                                      Obrig. 575 Rejeição: Autor do evento diverge do destinatário da NF-e
           - Se tpAutor=2-Empresa Destinatário:
              - CNPJ/CPF do Autor diverge do CNPJ/CPF do Destinatário da NF-e

2.26. Evento: Manifestação sobre Pedido de Transferência de Crédito de IBS em Operações de Sucessão
Função: Evento a ser gerado pela sucessora em relação às notas fiscais de transferência de crédito de outra sucessora da mesma empresa sucedida
  para informar aceite da transferência de crédito de IBS.
Autor: Empresa sucessora
Modelo: NF-e modelo 55
Código do Tipo de Evento: 212110
Observação: Evento Substitutivo, não passível de cancelamento.

2.26.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e212110_v1.00.xsd
#     Campo         Ele     Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento      G      P06       1-1       Detalhes do Evento
P18   versao         A      P17 N     1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento     E      P17 C     1-1   85 Descrição do evento: "Manifestação sobre Pedido de Transferência de Crédito de IBS em Operações de Sucessão"
P20   cOrgaoAutor    E      P17 N     1-1    2 Código da UF do autor do Evento
P21   tpAutor        E      P17 N     1-1    1 Informar 8=Empresa sucessora.
                                                Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros Órgãos.
P22 verAplic         E      P17 C     1-1 1-20 Versão do aplicativo do autor do evento.
P23 indAceitacao     E      P17 N     1-1    1 Indicador de aceitação do valor de transferência para a empresa que emitiu a nota referenciada.
                                                Valores: 0=Não Aceite; 1=Aceite.

2.26.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.26.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

#         Regra de Validação                                                                       Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                     Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                              autorização

2.27. Evento: Manifestação sobre Pedido de Transferência de Crédito de CBS em Operações de Sucessão
Função: Evento a ser gerado pela sucessora em relação às notas fiscais de transferência de crédito de outra sucessora da mesma empresa sucedida
  para informar aceite da transferência de crédito de CBS.
Autor: Empresa sucessora
Modelo: NF-e modelo 55
Código do Tipo de Evento: 212120
Observação: Evento Substitutivo, não passível de cancelamento.

2.27.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e212120_v1.00.xsd
#     Campo         Ele     Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento      G      P06       1-1       Detalhes do Evento
P18   versao         A      P17 N     1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento     E      P17 C     1-1   85 Descrição do evento: "Manifestação sobre Pedido de Transferência de Crédito de CBS em Operações de Sucessão"
P20   cOrgaoAutor    E      P17 N     1-1    2 Código da UF do autor do Evento
P21   tpAutor        E      P17 N     1-1    1 Informar 8=Empresa sucessora.
                                                Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros Órgãos.
P22 verAplic         E      P17 C     1-1 1-20 Versão do aplicativo do autor do evento.
P23 indAceitacao     E      P17 N     1-1    1 Indicador de aceitação do valor de transferência para a empresa que emitiu a nota referenciada.
                                                Valores: 0=Não Aceite; 1=Aceite.

2.27.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.27.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

#         Regra de Validação                                                                       Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                     Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                              autorização

2.28. Evento: Manifestação do Fisco sobre Pedido de Transferência de Crédito de IBS em Operações de
    Sucessão
Função: Evento a ser gerado pelo fisco em relação às notas fiscais de transferência de crédito para informar aceite ou não aceite da transferência de
  crédito de IBS.
Autor: Fisco
Modelo: NF-e modelo 55
Código do Tipo de Evento: 412120
Observação: Evento Substitutivo, não passível de cancelamento.

2.28.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e412120_v1.00.xsd
#     Campo            Ele   Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento         G    P06       1-1       Detalhes do Evento
P18   versao            A    P17 N     1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento        E    P17 C     1-1   94 Descrição do evento: "Manifestação do Fisco sobre Pedido de Transferência de Crédito de IBS em Operações de Sucessão"
P20   cOrgaoAutor       E    P17 N     1-1    2 Código da UF do autor do Evento
P21   tpAutor           E    P17 N     1-1    1 Informar 5=Fisco
P22   verAplic          E    P17 C     1-1 1-20 Versão do aplicativo do autor do evento.
P23   indDeferimento    E    P17 N     1-1    1 Indicador de deferimento do valor de transferência para a empresa que emitiu a nota referenciada.
                                                 Valores: 0=Indeferido; 1=Deferido.
P24 cMotivo            E     P17 N     1-1    1 1=Falta de manifestação de todas as sucessoras; 2=Outros.

#   Campo             Ele Pai Tipo Ocor. Tam. Descrição/Observação
P25 xMotivo            E P17 C      1-1 1-500

2.28.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.28.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

#         Regra de Validação                                                                     Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                   Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                            autorização

2.29. Evento: Manifestação do Fisco sobre Pedido de Transferência de Crédito de CBS em Operações de
    Sucessão
Função: Evento a ser gerado pelo fisco em relação às notas fiscais de transferência de crédito para informar aceite ou não aceite da transferência de
  crédito de CBS.
Autor: Fisco
Modelo: NF-e modelo 55
Código do Tipo de Evento: 412130
Observação: Evento Substitutivo, não passível de cancelamento.

2.29.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e412130_v1.00.xsd
#     Campo           Ele   Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento        G    P06       1-1       Detalhes do Evento
P18   versao           A    P17 N     1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento       E    P17 C     1-1   94 Descrição do evento: "Manifestação do Fisco sobre Pedido de Transferência de Crédito de CBS em Operações de Sucessão"
P20   cOrgaoAutor      E    P17 N     1-1    2 Código da UF do autor do Evento

#     Campo            Ele   Pai Tipo Ocor. Tam. Descrição/Observação
P21   tpAutor           E    P17 N     1-1   1 Informar 5=Fisco.
P22   verAplic          E    P17 C     1-1 1-20 Versão do aplicativo do autor do evento.
P23   indDeferimento    E    P17 N     1-1   1 Indicador de deferimento do valor de transferência para a empresa que emitiu a nota referenciada.
                                                 Valores: 0=Indeferido; 1=Deferido.
P24 cMotivo            E     P17 N     1-1   1 1=Falta de manifestação de todas as sucessoras; 2=Outros.
P25 xMotivo            E     P17 C     1-1 1-500

2.29.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.29.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

#         Regra de Validação                                                                         Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                       Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                                autorização

2.30. Evento: Apresentação para Desembaraço Fiscal em área incentivada
Função: Registrar o momento da entrada dos bens nessas áreas, nos termos do art. 537, §2º do RIBS, sendo utilizado como marco temporal para a
  cobrança do IBS incidente sobre a entrada na Zona Franca de Manaus e nas Áreas de Livre Comércio de bens materiais que tenham sido
  contemplados com a redução a zero de alíquotas prevista nos artigos 517 e 528 do RIBS, respectivamente.
Modelo: NF-e modelo 55
Autor do Evento: Fisco
Código do Tipo de Evento: 412150
Observação: Evento passível de cancelamento, podendo ter somente 1 evento deste tipo (se cancelar, não pode emitir outro). Gerado somente pelas
  UF: AC, AM, AP, RO, RR (a UF que gera o Evento será a UF de Destino da Nota).

2.30.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e412150_v1.00.xsd
#     Campo         Ele     Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento      G      P06       1-1       Detalhes do Evento
P18   versao         A      P17  N    1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento     E      P17  C    1-1   56 Descrição do evento: "Apresentação para Desembaraço Fiscal em área incentivada"
P20   cOrgaoAutor    E      P17  N    1-1    2 Código da UF do autor do Evento
P21   tpAutor        E      P17  N    1-1    1 Informar 5=Fisco.
                                                Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros Órgãos.
P22 verAplic         E      P17  C    1-1  1-20 Versão do aplicativo do autor do evento.
P23 xObs             E      P17  C    0-1 1-255

2.30.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.30.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

#         Regra de Validação                                                                      Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                    Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                              autorização
P20-10    cOrgaoAutor difere de “12-AC”, “13-AM”, “16-AP”, “11-RO”, “14-RR”                       Obrig. 1366 Rejeição: Código do Órgão do Autor do Evento não
                                                                                                              autorizado
P20-20 CNPJ do Certificado Digital não autorizado para o cOrgaoAutor informado                    Obrig. 1367 Rejeição: CNPJ não autorizado
*** Banco de Dados: Evento
3P15-10 Acesso BD de Eventos (Chave: Chave de Acesso, tpEvento):                                  Obrig.   825 Rejeição: Não permitido mais de um Evento deste tipo para a
           - Existe outro Evento (cancelado ou não) de “412150-Apresentação para Desembaraço                   NF-e
             Fiscal em área incentivada” para a NF-e.

2.31. Evento: Conclusão do Desembaraço Fiscal em área incentivada
Função: Registrar a conclusão do processo de desembaraço pela administração tributária da área incentivada do destinatário nos termos do art. 537
  do RIBS.
Modelo: NF-e modelo 55
Autor do Evento: Fisco
Código do Tipo de Evento: 412154

Observação: Evento passível de cancelamento, podendo ter somente 1 evento deste tipo (se cancelar, não pode emitir outro). Gerado somente pelas
  UF: AC, AM, AP, RO, RR (a UF que gera o Evento será a UF de Destino da Nota).

2.31.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML: envEventoNFe_v9.99.xsd
Schema XML - parte específica: e412154_v1.00.xsd
#     Campo         Ele     Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento      G      P06       1-1       Detalhes do Evento
P18   versao         A      P17  N    1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento     E      P17  C    1-1   51 Descrição do evento: "Conclusão do Desembaraço Fiscal em área incentivada"
P20   cOrgaoAutor    E      P17  N    1-1    2 Código da UF do autor do Evento
P21   tpAutor        E      P17  N    1-1    1 Informar 5=Fisco.
                                                Valores: 1=Empresa Emitente, 2=Empresa destinatária, 3=Empresa, 5=Fisco, 6=RFB, 8=Empresa sucessora, 9=Outros Órgãos.
P22 verAplic         E      P17  C    1-1  1-20 Versão do aplicativo do autor do evento.
P23 xObs             E      P17  C    0-1 1-255

2.31.2. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

#         Regra de Validação                                                                      Aplic. Msg Descrição Erro
P12-10    Modelo DFe = 65-NFCe                                                                    Obrig. 491 Rejeição: Tipo de Evento inválido para o ambiente de
                                                                                                              autorização
P20-10    cOrgaoAutor difere de “12-AC”, “13-AM”, “16-AP”, “11-RO”, “14-RR”                       Obrig. 1366 Rejeição: Código do Órgão do Autor do Evento não
                                                                                                              autorizado
P20-20 CNPJ do Certificado Digital não autorizado para o cOrgaoAutor informado                    Obrig. 1367 Rejeição: CNPJ não autorizado
*** Banco de Dados: Evento
3P15-10 Acesso BD de Eventos (Chave: Chave de Acesso, tpEvento):                                  Obrig.   825 Rejeição: Não permitido mais de um Evento deste tipo para a
           - Existe outro Evento (cancelado ou não) de “412154-Conclusão do Desembaraço Fiscal em              NF-e
             área incentivada” para a NF-e.

2.32. Evento: Cancelamento de Evento
Função: Permitir que o autor de um Evento já autorizado possa proceder o seu cancelamento.
Modelo: NF-e modelo 55

Autor do Evento: O mesmo Autor do Evento que está sendo cancelado.
Tipo de Evento (Código - Descrição): 110001 - Cancelamento de Evento

2.32.1. Leiaute Mensagem de Entrada
Estrutura XML da parte específica do evento, a ser inserida na tag detEvento (P17) da Parte Geral do Web Service de Registro de Eventos especificada
na seção 5.8 do MOC.

Schema XML - parte genérica: envEventoNFe_v9.99.xsd
#     Campo            Ele    Pai   Tipo   Ocor.   Tam. Descrição/Observação
P04   evento            G     P01   xml    1-20      -  Evento, um lote pode conter até 20 eventos
P05   versao            A     P04    N      1-1     2v2 Versão do leiaute do evento
P06   infEvento         G     P04     -     1-1      -  Grupo de informações do registro do Evento
P07   Id               ID     P06    C      1-1     54 Identificador da TAG a ser assinada, formado por “ID” + tpEvento + Chave da NF-e + nSeqEvento
P08   cOrgao            E     P06    N      1-1      2  Informar o código da UF para este evento
P09   tpAmb             E     P06    N      1-1      1  Identificação do Ambiente: 1- Produção; 2- Homologação;
P10   CNPJ             CE     P06    N      1-1     14 CNPJ do autor do evento
P11   CPF              CE     P06    N      1-1     11 CPF do autor do evento
P12   chNFe             E     P06    N      1-1     44 Chave de Acesso da NF-e à qual o evento será vinculado
P13   dhEvento          E     P06    D      1-1      -  Data e hora do evento no formato AAAA-MM-DD-Thh:mm:ssTZD (UTC – Universal Coordinated Time)
P14   tpEvento          E     P06    N      1-1      6  Informar “110001”
P15   nSeqEvento        E     P06    N      1-1     1-2 Informar o número de sequência do Evento a ser cancelado
P16   verEvento         E     P06    N      1-1     2v2 Versão do grupo de detalhe do evento.

Schema XML - parte específica: e110001_v1.00.xsd
#     Campo         Ele     Pai Tipo Ocor. Tam. Descrição/Observação
P17   detEvento      G      P06   -   1-1       Detalhes do Evento
P18   versao         A      P17  N    1-1   2v2 Versão do leiaute do evento (P16)
P19   descEvento     E      P17  C    1-1   22 Informar “Evento de Cancelamento”
P20   cOrgaoAutor    E      P17  N    1-1    2  Código da UF do autor do Evento
P22   verAplic       E      P17  C    1-1  1-20 Versão do aplicativo do autor do evento.
P23   tpEventoAut    E      P17  N    1-1    6  Código do evento autorizado a ser cancelado. Por este Evento podem ser cancelados os Eventos conforme previsto nesta NT.
P24   nProtEvento    E      P17  N    1-1 15,17 Informar o número do Protocolo de Autorização do Evento a ser cancelado

2.32.2. Leiaute Mensagem de Retorno
Estrutura XML com a mensagem do resultado da transmissão, conforme retorno do Web Service de Registro de Eventos – Parte Geral, especificado
no item 5.8.2 do MOC.

2.32.3. Validação das Regras de Negócio – Específicas
Serão aplicadas as regras de validação gerais apresentadas no item 5.8.4 do MOC e as regras de negócio específicas listadas a seguir.

   #                                            Regra de Validação                                    Aplic. Msg                      Descrição Erro
P23-10   Tipo do evento a ser cancelado difere de 110300, 112120, 112124, 112130, 112140, 112160,     Obrig. 215 Rejeição: Falha no esquema XML
             211122, 211124, 211130, 211158, 211170, 211190, 412150, 412154                                       Observação: Validação realizada pelo Schema XML
P23-20 Se tipo do evento a ser cancelado igual a 211122:                                              Obrig. 1355 Rejeição: Ambiente de Autorização difere de Ambiente
           - Ambiente difere de Ambiente Nacional                                                                 Nacional
P23-30 Se tipo do evento a ser cancelado difere de 211122:                                            Obrig. 1356 Rejeição: Ambiente de Autorização difere de SVRS
           - Ambiente difere de SVRS
*** Banco de Dados: Evento a ser cancelado
1P06-10 Acesso BD de Eventos (Chave: Chave de Acesso, tpEventoAut, nSeqEvento):                       Obrig.   459 Rejeição: Cancelamento de Evento inexistente
           - Evento inexistente
1P10-10    - CNPJ/CPF do Autor do Evento de Cancelamento diverge do CNPJ/CPF do Autor do Evento a     Obrig. 1113 Rejeição: Autor do Evento de Cancelamento diverge do
             ser cancelado                                                                                        Autor do Evento a ser cancelado
1P20-10    - cOrgaoAutor do Evento de Cancelamento diverge do cOrgaoAutor do Evento a ser cancelado   Obrig. 1178 Rejeição: Órgão do Autor do Evento de Cancelamento
                                                                                                                  diverge do órgão do Autor do Evento a ser cancelado
1P24-10    - Número do Protocolo diverge                                                              Obrig. 460 Rejeição: Protocolo do Evento difere do cadastrado
*** Banco de Dados: Evento já cancelado
2P06-10 Acesso BD de Eventos (Chave: Chave de Acesso, tpEvento=110001, tpEventoAut, nSeqEvento):      Obrig.   573 Rejeição: Duplicidade de Evento
           - Evento já cancelado (existe tpEvento=110001 para o Evento a ser cancelado)
```
