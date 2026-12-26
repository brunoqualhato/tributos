---
titulo: "Nota Técnica NF-e/NFC-e nº 2026.013, versão 1.00, de 18 de dezembro de 2026 (Adequações da NF-e e da NFC-e ao Imposto Seletivo)"
esfera: "Federal"
orgao: "Secretaria Especial da Receita Federal do Brasil / ENCAT - CONFAZ"
tipo: "Nota Técnica"
numero: "2026.013"
data: "2026-12-18"
ano: "2026"
tema_tributario: "Reforma Tributária e Transição"
tributos_afetados: ["IBS", "CBS", "Imposto Seletivo"]
situacao: "Em vigor"
revogada: false
fonte: "https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=04BIflQt1aY="
ementa: "Divulga as adequações dos leiautes e das regras de validação da NF-e e da NFC-e ao Imposto Seletivo, com os campos do grupo UB e do grupo W03."
data_consulta: "2026-12-26"
versao_texto: "Versão 1.00 (PDF oficial, 18/12/2026)"
---

# Nota Técnica NF-e/NFC-e nº 2026.013, versão 1.00, de 18 de dezembro de 2026 (Adequações da NF-e e da NFC-e ao Imposto Seletivo)

> **Nota editorial.** Texto extraído da camada de texto do PDF oficial da Nota Técnica 2026.013, versão 1.00, divulgado no Portal Nacional da NF-e (11 páginas), consultado em 26/12/2026. A data do documento (18/12/2026) é a de publicação da versão, lida na lista de Notas Técnicas do portal. Nenhum Ato Técnico Conjunto do acervo fixa esta versão. Foram removidos a capa, o sumário, os cabeçalhos e rodapés repetidos e a numeração de página. Os 3 títulos de primeiro nível do sumário viraram seções e o texto de cada uma, com os quadros e os leiautes, ficou em bloco de texto que mantém as colunas do PDF. O texto que antecede esses títulos e não consta do sumário ficou em seção própria (Controle de Versões). Figuras e imagens do PDF não foram convertidas. Em caso de dúvida, prevalece o PDF. O portal só entrega o PDF com cookie de sessão; o link da fonte é a página de lista de Notas Técnicas, onde a versão consta como "Publicada em 18/12/2026". Fundamento: arts. 409 e 411 da Lei Complementar nº 214/2025 e Lei nº 15.588/2026 (`federal/leis-ordinarias/lei-15588-2026-cide-digital.md`). Complementa a NT 2025.002 (`reforma-tributaria/documentos-fiscais-eletronicos/nota-tecnica-nfe-2025-002-v1-62-leiaute-ibs-cbs-is.md`).

## Controle de Versões

```text
 Versão      Publicação            Descrição

 1.00        12/2026               Inserção de campos e regras de validação para utilização na apuração do Imposto Seletivo.

Histórico de Alterações / Cronograma

 Versão                          Histórico de atualizações                              Implantação         Implantação
                                                                                           Teste             Produção

                  Criação de novos campos                                                25/01/2027          02/02/2027
   1.00
                  Regras de validação                                                    25/01/2027          15/03/2027
```

## 1. Introdução

```text
O art. 409 da Lei Complementar nº 214, de 16 de janeiro de 2025, instituiu o Imposto Seletivo
incidente sobre a produção, a extração, a comercialização e a importação de bens e serviços
prejudiciais à saúde ou ao meio ambiente. Além disso, o art. 411 da mesma Lei Complementar
atribuiu à Secretaria Especial da Receita Federal do Brasil (RFB) a competência para a
administração e a fiscalização desse imposto.

Posteriormente, a Lei nº 15.588, de 15 de dezembro de 2026, estabeleceu as alíquotas e as
normas complementares aplicáveis ao Imposto Seletivo para o ano-calendário de 2027, no âmbito
do Regime de Implementação Gradual.

Com fundamento nesses dispositivos, esta Nota Técnica passa a disciplinar integralmente os
campos do Imposto Seletivo e suas respectivas regras de validação, substituindo, nesse tema
específico, todas as versões anteriores das Notas Técnicas 2025.002 da Reforma Tributária do
Consumo (RTC). A partir desta publicação, todas as alterações relacionadas aos campos e às
regras de validação do Imposto Seletivo serão realizadas por meio de novas versões desta Nota
Técnica.

As tabelas cClassTribIS e NCMIS, citadas no leiaute e nas regras de validação, são publicadas em
Informe Técnico do Imposto Seletivo.
```

## 2. Leiaute da NF-e (Modelo 55 e 65)

```text
Grupo UB. Informações dos tributos IBS / CBS e Imposto Seletivo
#        ID       Campo          Descrição                                           Ele    Pai   Tipo Ocor.   Tam. Observação
324.01   UB01     IS             Informações do Imposto Seletivo                      G    M01      -   0-1      -
324.02   UB02     CSTIS          Código de Situação Tributária do Imposto Seletivo    E    UB01    N    1-1      3  Utilizar tabela cClassTribIS, aba CSTIS
324.03   UB03     cClassTribIS   Código de Classificação Tributária do Imposto        E    UB01    N    1-1      6  Utilizar tabela cClassTribIS, aba cClassIS
                                 Seletivo
324.04   UB04     gIS            Grupo de Informações do Imposto Seletivo            G     UB01    -    0-1      -  Observação: a obrigatoriedade ou vedação do
                                                                                                                    preenchimento deste grupo está condicionada
                                                                                                                    ao indicador “ind_gIS” da tabela cClassTribIS,
                                                                                                                    aba CSTIS.
324.05   UB05     vBCIS          Valor da Base de Cálculo do Imposto Seletivo        E     UB04    N    1-1    13v2 Regra geral: a base de cálculo do Imposto Seletivo é
                                                                                                                    a definida na Lei Complementar nº 214/2025, arts.
                                                                                                                    414 a 417, conforme a operação:
                                                                                                                      - na comercialização, o valor de venda;
                                                                                                                      - na arrematação, o valor de arremate;
                                                                                                                      - na transferência não onerosa, no consumo do
                                                                                                                        bem pelo fabricante e na extração de bem
                                                                                                                        mineral, o valor de referência;
                                                                                                                      - na incorporação do bem produzido ao ativo
                                                                                                                        imobilizado, o valor contábil;
                                                                                                                      - nas demais hipóteses, o valor de mercado do
                                                                                                                        bem.
                                                                                                                    Caso específico - produtos fumígenos, até
                                                                                                                    31/12/2027 (Lei nº 15.588/2026, art. 22, I; Lei
                                                                                                                    Complementar nº 214/2025, art. 414, III, “a” e “c”): na
                                                                                                                    comercialização, na transferência não onerosa e no
                                                                                                                    consumo pelo fabricante, a base de cálculo é o valor
                                                                                                                    de referência, que corresponde:
                                                                                                                       a) para os produtos fumígenos com preço de
                                                                                                                          venda tabelado no varejo, ao resultado da
                                                                                                                          aplicação do percentual de 15% (quinze por
                                                                                                                          cento) sobre o preço de venda a varejo; e
                                                                                                                       b) para os produtos fumígenos sem preço de
                                                                                                                          venda tabelado no varejo, ao valor líquido de
                                                                                                                          venda, excluídos o ICMS, a CBS e o IBS,
                                                                                                                          praticado na primeira operação entre partes
                                                                                                                          não relacionadas, conforme definidas no art. 5º,
                                                                                                                          § 2º a § 5º, da Lei Complementar nº 214/2025.
                                                                                                                    Na hipótese do item (a), os valores
                                                                                                                    correspondentes a acréscimos ou decréscimos

#        ID       Campo                 Descrição                                        Ele    Pai    Tipo Ocor.   Tam. Observação
                                                                                                                         incidentes sobre o fornecimento dos bens na
                                                                                                                         operação comercial não serão considerados na
                                                                                                                         determinação da base de cálculo do Imposto
                                                                                                                         Seletivo.
                                                                                                                         Nas demais operações com produtos fumígenos,
                                                                                                                         aplica-se a regra geral.
                                                                                                                         A regra da base de cálculo de cada código
                                                                                                                         cClassTribIS e de cada produto, e a precedência
                                                                                                                         entre elas, constam das tabelas cClassTribIS e
                                                                                                                         NCMIS, publicadas em Informe Técnico do Imposto
                                                                                                                         Seletivo.
324.05a UB05a gInfAlcool                Grupo de Informações Bebida Alcoólica            G     UB04     -    0-1      -  Observação: A obrigatoriedade ou vedação do
                                                                                                                             preenchimento deste grupo está condicionada ao
                                                                                                                             indicador “ind_gInfAlcool” da tabela NCMIS.
324.05b UB05b     pAlcool               Percentual de teor alcoólico da bebida.          E     UB05a    N    1-1     2v1 Percentual de teor alcoólico da bebida, preenchido
                                                                                                                         para os códigos NCM das posições 22.03, 22.04,
                                                                                                                         22.05, 22.06 e 22.08.
                                                                                                                         Exemplo: se o produto tiver 13% de teor alcoólico o
                                                                                                                             campo deve ser preenchido com 13.0.
324.05c UB05c     vTotalAlcoolFornecido Volume total de fornecimento de álcool no ano-   E     UB05a    N    0-1    13v2 Preencher com o somatório do produto do teor
                                        calendário anterior.                                                             alcoólico pelo volume, expresso em litros de álcool,
                                                                                                                         das bebidas alcoólicas fornecidas no ano-calendário
                                                                                                                         anterior por todos os estabelecimentos do
                                                                                                                         contribuinte e pelas pessoas jurídicas que sejam
                                                                                                                         partes relacionadas a ele (Lei nº 15.588/2026, art.
                                                                                                                         22, § 1º, I e II).
                                                                                                                         Na associação ou cooperativa de pequenos
                                                                                                                         produtores (Lei nº 15.588/2026, art. 22, § 1º, III, “b”),
                                                                                                                         o volume informado é o da própria entidade mais o
                                                                                                                         das partes relacionadas a ela, na definição da Lei
                                                                                                                         Complementar nº 214/2025, art. 5º, § 2º a § 5º.
                                                                                                                         O preenchimento desse campo é declaração de que
                                                                                                                         o emitente é pequeno produtor de bebidas alcoólicas
                                                                                                                         nos termos do art. 22, § 1º, III, da Lei nº 15.588/2026
                                                                                                                         e do § 7º do art. 422 da Lei Complementar 214/2025.
                  -x-
324.06   UB06     pIS                   Alíquota do Imposto Seletivo (em percentual)     E     UB04     N    1-1    3v2-4 Alíquota ad valorem do Imposto Seletivo
324.07   UB07     adRemIS               Alíquota específica por unidade de medida        E     UB04     N    0-1    3v2-4 Preenchido para os produtos que tiverem alíquota
                                        apropriada                                                                        por unidade específica (adRem): cigarros que
                                                                                                                          contenham tabaco, exceto os feitos à mão, e
                                                                                                                          cigarrilhas (Lei nº 15.588/2026, art. 19, § 1º, II).
                                                                                                                          Observação: a obrigatoriedade ou vedação do
                                                                                                                              preenchimento deste campo está condicionada
                                                                                                                              ao indicador “ind_adRemIS” da tabela NCMIS.

#        ID       Campo          Descrição                                    Ele Pai       Tipo Ocor.    Tam. Observação
324.08   UB08     -x-            Sequência XML                                 G UB04         -   0-1       -
324.09   UB09     uTrib          Unidade de Medida Tributável                  E UB08        C    1-1      1-6 Preencher para cigarros e cigarrilhas com alíquota
                                                                                                                específica (adRemIS ou, na tributação regular,
                                                                                                                adRemRegIS), com a unidade da tabela NCMIS:
                                                                                                                “20UN” (vintena – 20 unidades de cigarro).
324.10   UB10     qTrib          Quantidade Tributável                         E    UB08     N    1-1    11v0-4 Quantidade na unidade tributável para cigarros e
                                                                                                                cigarrilhas com alíquota específica (adRemIS ou, na
                                                                                                                tributação regular, adRemRegIS).
                                                                                                                Observação: a obrigatoriedade ou vedação do
                                                                                                                    preenchimento deste campo está condicionada
                                                                                                                    ao indicador “ind_qTrib” da tabela NCMIS.
                                                                                                                Exemplo: 2 pacotes de cigarros contendo, cada um,
                                                                                                                    10 maços/vintenas* de cigarro:
                                                                                                                    infNFe.det.imposto.IS.gIS.uTrib = 20UN
                                                                                                                    infNFe.det.imposto.IS.gIS.qTrib = 10 * 2 = 20
                                                                                                                    *vintena: 20 (vinte) unidades de cigarro
                                                                                                                          vIS = 20 * adRemIS + vBCIS * pIS/100
324.10a UB10a gRed               Grupo de informações da redução de alíquota ad G   UB04     -    0-1       -   A redução de alíquota se refere à parcela ad
                                 valorem                                                                        valorem, não interferindo na alíquota específica
                                                                                                                quando existir, exceto na redução de 100%, em
                                                                                                                que a alíquota específica (adRemIS) também é
                                                                                                                zero.
                                                                                                                Observação: a obrigatoriedade ou vedação do
                                                                                                                    preenchimento deste grupo está condicionada
                                                                                                                    ao indicador “ind_gRed” da tabela cClassTribIS,
                                                                                                                    aba CSTIS.
324.10b UB10b     pRedAliqIS     Percentual da redução de alíquota             E    UB10a    N    1-1    3v2-4
324.10c UB10c     pAliqEfetIS    Alíquota Efetiva do Imposto Seletivo que será E    UB10a    N    1-1    3v2-4 Alíquota efetiva, após aplicação da redução de
                                 aplicada à Base de Cálculo (em percentual)                                     alíquota
                  -x-
324.11   UB11     vIS            Valor do Imposto Seletivo                     E    UB04     N    1-1    13v2 Caso tenha incidência de Alíquota Específica
                                                                                                              (adRem) e não tenha redução de alíquota:
                                                                                                                  vIS=(vBCIS * pIS/100) + (adRemIS * qTrib)
                                                                                                              Caso tenha incidência de Alíquota Específica
                                                                                                              (adRem) e tenha redução de alíquota ad valorem:
                                                                                                                  vIS=vBCIS * pAliqEfetIS/100 + (adRemIS * qTrib)
                                                                                                              Caso não tenha incidência de Alíquota Específica
                                                                                                              (adRem) e não tenha redução de alíquota:
                                                                                                                  vIS = vBCIS * pIS/100
                                                                                                              Caso não tenha incidência de Alíquota Específica
                                                                                                              (adRem), mas tenha redução de alíquota ad
                                                                                                              valorem:
                                                                                                                  vIS = vBCIS * pAliqEfetIS /100

#       ID    Campo                    Descrição                                           Ele Pai     Tipo Ocor.   Tam. Observação
324.11a UB11a gTribRegular             Grupo de informações da Tributação Regular           G UB04       -   0-1      -  Grupo de informações da Tributação Regular.
                                                                                                                         Informar como seria a tributação caso não
                                                                                                                         cumprida a condição resolutória/suspensiva.
                                                                                                                         Observação: a obrigatoriedade ou vedação do
                                                                                                                              preenchimento deste grupo está condicionada
                                                                                                                              ao indicador “ind_gTribRegular” da tabela
                                                                                                                              cClassTribIS, aba cClassIS.
                                                                                                                         Exemplo: Produtos adquiridos por lojas francas
                                                                                                                              vindos do exterior (importação) ou no mercado
                                                                                                                              interno.
324.11b UB11b     CSTRegIS             Código de Situação Tributária do Imposto Seletivo   E   UB11a    N    1-1      3  Utilizar a tabela cClassTribIS, aba CSTIS
324.11c UB11c     cClassTribRegIS      Código de Classificação Tributária do Imposto       E   UB11a    N    1-1      6  Utilizar a tabela cClassTribIS, aba cClassIS
                                       Seletivo
324.11d UB11d     pAliqEfetRegIS       Valor da alíquota efetiva do Imposto Seletivo em    E   UB11a    N    1-1    3v2-4
                                       percentual
324.11e UB11e     adRemRegIS           Alíquota específica por unidade de medida           E   UB11a    N    0-1    3v2-4
                                       apropriada
324.11f UB11f     vTribRegIS           Valor do Imposto Seletivo na tributação regular     E   UB11a    N    1-1    13v2 Caso tenha incidência de Alíquota Específica
                                                                                                                         (adRem):
                                                                                                                            vTribRegIS = (vBCIS * pAliqEfetRegIS/100) +
                                                                                                                               (adRemRegIS * qTrib)
                                                                                                                         Caso não tenha incidência de Alíquota Específica
                                                                                                                         (adRem):
                                                                                                                            vTribRegIS = vBCIS * pAliqEfetRegIS /100
```

## 3. Regras de Validação

```text
Grupo UB. Informações dos tributos IBS / CBS e Imposto Seletivo
 Campo Modelo                                   Regra de Validação                                      Aplic. Msg                      Descrição Erro
UB01-10 55/65 Não é permitido uso do Imposto Seletivo (grupo: imposto/IS) para este cClassTribIS. Nota: Obrig. 1011 Rejeição: Não é permitido uso do Imposto Seletivo para
              Implementação Futura.                                                                                 esta classificação da operação [nItem: 999]
UB01-20 55/65 É exigido uso do Imposto Seletivo (grupo: imposto/IS) para este cClassTribIS. Nota:       Obrig. 1012 Rejeição: É exigido o uso do Imposto Seletivo para esta
              Implementação Futura.                                                                                 classificação da operação [nItem: 999]

 Campo Modelo                                     Regra de Validação                                    Aplic. Msg                      Descrição Erro
 UB01-25 55/65 NCM (tag: prod/NCM) não consta da tabela NCMIS ou não está vigente na data de            Obrig. 1011 Rejeição: NCM informado não está sujeito ao Imposto
               emissão (tag: dhEmi):                                                                                Seletivo [nItem: 999]
                 - Grupo do Imposto Seletivo informado indevidamente (grupo: imposto/IS, id: UB01)
               Exceção: Não se aplica aos casos abaixo quando referenciarem NF-e/NFC-e emitida em
                   mês em que o NCM do item constava da tabela NCMIS com linha vigente. Considerar
                   ano e mês da chave de acesso da nota referenciada no cabeçalho (grupo: NFref, id:
                   BA01) ou no item (grupo: DFeReferenciado, id: VC01):
                 - Nota de Devolução de Mercadoria (tag: finNFe=4);
                 - ou Nota Complementar (tag: finNFe=2);
                 - ou Nota de Crédito do tipo “01-Multa e Juros” (tag: tpNFCredito=01);
                 - ou Nota de Crédito do tipo “03-Retorno por Recusa Total na Entrega ou por Não
                   Localização do Destinatário na Tentativa de Entrega” (tag: tpNFCredito=03);
                 - ou Nota de Crédito do tipo “04-Redução de valores” (tag: tpNFCredito=04);
                 - ou Nota de Crédito do tipo “06-Retorno por Recusa Parcial na Entrega” (tag:
                   tpNFCredito=06);
                 - ou Nota de Débito do tipo “04-Multa e Juros” (tag: tpNFDebito=04);
                 - ou Nota de Débito do tipo “09-Retorno por Recusa Parcial na Entrega” (tag:
                   tpNFDebito=09);
               Observação 1: No caso de NF-e de Devolução de mercadorias (tag: finNFe=4), a chave
                   de acesso pode estar referenciada no cabeçalho (grupo: NFref, id: BA01) ou no item
                   (grupo: DFeReferenciado, id: VC01).
               Observação 2: Consultar a tabela NCMIS.
 UB01-30 55/65 É exigido uso do Imposto Seletivo (grupo: imposto/IS) para este NCM.                     Obrig. 1013 Rejeição: É exigido o uso do Imposto Seletivo para este
               Nota: Implementação Futura                                                                           NCM [nItem: 999]
               Se NCM (tag: prod/NCM) consta na tabela NCMIS com vigência na data de emissão (tag:
               dhEmi):
                   - Grupo do Imposto Seletivo não informado (grupo: imposto/IS, id: UB01)
               Exceção 1: Essa regra não se aplica ao MEI (tag: CRT=4)
               Exceção 2: Essa regra não se aplica ao contribuinte Produtor Rural (CCC, tpIE = “5-IE de
                   Produtor Rural”).
               Exceção 3: Não se aplica à NF-e de Entrada emitida pelo importador (tag: tpNF=0 e
                   CFOP iniciado por 3).
               Exceção 4: Não se aplica aos tipos de Nota de Crédito e de Débito que não possuem o
                   grupo do Imposto Seletivo:
                 - Nota de Crédito do tipo "02-Apropriação de crédito presumido de IBS sobre o saldo
                   devedor na ZFM (art. 450, § 1º, LC 214/25)" (tpNFCredito=02);
                 - ou Nota de Crédito do tipo "05-Transferência de crédito na sucessão"
                   (tpNFCredito=05);
                 - ou Nota de Débito do tipo "01-Transferência de créditos para Cooperativas"
                   (tpNFDebito=01);
                 - ou Nota de Débito do tipo "02-Anulação de Crédito por Saídas Imunes/Isentas"
                   (tpNFDebito=02);
                 - ou Nota de Débito do tipo "03-Débitos de notas fiscais não processadas na apuração"
                   (tpNFDebito=03);
                 - ou Nota de Débito do tipo "05-Transferência de crédito na sucessão" (tpNFDebito=05);

 Campo     Modelo                                     Regra de Validação                                   Aplic. Msg                     Descrição Erro
                    - ou Nota de Débito do tipo "06-Pagamento antecipado" (tpNFDebito=06);
                    - ou Nota de Débito do tipo "07-Perda em estoque (Perecimento, Perda, Furto, Roubo)"
                      (tpNFDebito=07);
                    - ou Nota de Débito do tipo "08-Desenquadramento do SN” (tpNFDebito=08).
                  Exceção 5: Não se aplica aos casos abaixo quando referenciarem NF-e/NFC-e emitida
                      antes de fevereiro de 2027. Considerar ano e mês da chave de acesso da nota
                      referenciada no cabeçalho (grupo: NFref, id: BA01) ou no item (grupo:
                      DFeReferenciado, id: VC01):
                    - Nota de Devolução de Mercadoria (tag: finNFe=4);
                    - ou Nota Complementar (tag: finNFe=2);
                    - ou Nota de Crédito do tipo “01-Multa e Juros” (tag: tpNFCredito=01);
                    - ou Nota de Crédito do tipo “03-Retorno por Recusa Total na Entrega ou por Não
                      Localização do Destinatário na Tentativa de Entrega” (tag: tpNFCredito=03);
                    - ou Nota de Crédito do tipo “04-Redução de valores” (tag: tpNFCredito=04);
                    - ou Nota de Crédito do tipo “06-Retorno por Recusa Parcial na Entrega” (tag:
                      tpNFCredito=06);
                    - ou Nota de Débito do tipo “04-Multa e Juros” (tag: tpNFDebito=04);
                    - ou Nota de Débito do tipo “09-Retorno por Recusa Parcial na Entrega” (tag:
                      tpNFDebito=09).
                  Observação 1: No caso de NF-e de Devolução de mercadorias (tag: finNFe=4), a chave
                      de acesso pode estar referenciada no cabeçalho (grupo: NFref, id: BA01) ou no item
                      (grupo: DFeReferenciado, id: VC01).
                  Observação 2: Consultar a tabela NCMIS.
 UB02-10    55/65 Se CST do Imposto Seletivo for informado, este deve existir na tabela de Código de       Obrig. 1014 Rejeição: CSTIS inexistente [nItem: 999]
                  Situação Tributária (tag: imposto/IS/CSTIS).
                  Nota: Implementação Futura
                  Se informado grupo do Imposto Seletivo (grupo: imposto/IS, id: UB01):
                    - CSTIS (tag: imposto/IS/CSTIS) não existe.
                  Observação: Consultar a tabela cClassTribIS, aba CSTIS
 UB02-15    55/65 Se informado grupo do Imposto Seletivo (grupo: imposto/IS, id: UB01):                    Obrig. 1012 Rejeição: CSTIS fora da vigência na data de emissão
                    - CSTIS (tag: imposto/IS/CSTIS) fora de vigência na data de emissão (tag: dhEmi).                  [nItem: 999]
                  Exceção: Não se aplica aos casos abaixo quando referenciarem NF-e/NFC-e emitida em
                      mês em que o CSTIS informado estava vigente. Considerar ano e mês da chave de
                      acesso da nota referenciada no cabeçalho (grupo: NFref, id: BA01) ou no item (grupo:
                      DFeReferenciado, id: VC01):
                    - Nota de Devolução de Mercadoria (tag: finNFe=4);
                    - ou Nota Complementar (tag: finNFe=2);
                    - ou Nota de Crédito do tipo “01-Multa e Juros” (tag: tpNFCredito=01);
                    - ou Nota de Crédito do tipo “03-Retorno por Recusa Total na Entrega ou por Não
                      Localização do Destinatário na Tentativa de Entrega” (tag: tpNFCredito=03);
                    - ou Nota de Crédito do tipo “04-Redução de valores” (tag: tpNFCredito=04);
                    - ou Nota de Crédito do tipo “06-Retorno por Recusa Parcial na Entrega” (tag:
                      tpNFCredito=06);
                    - ou Nota de Débito do tipo “04-Multa e Juros” (tag: tpNFDebito=04);

 Campo     Modelo                                       Regra de Validação                                       Aplic. Msg                       Descrição Erro
                       - ou Nota de Débito do tipo “09-Retorno por Recusa Parcial na Entrega” (tag:
                         tpNFDebito=09);
                    Observação: Consultar a tabela cClassTribIS, aba CSTIS.
 UB02-20    55/65   Se informado grupo do Imposto Seletivo (grupo: imposto/IS, id: UB01):                        Obrig. 1016 Rejeição: CSTIS incompatível com o cClassTribIS
                       - CSTIS (tag: imposto/IS/CSTIS) difere dos três primeiros dígitos do campo                            informado [nItem: 999]
                         cClassTribIS (tag: imposto/IS/cClassTribIS)
 UB03-10    55/65   Se cClassTribIS for informado, este deve existir na tabela de Classificação Tributária do    Obrig. 1015 Rejeição: cClassTribIS inexistente [nItem: 999]
                    Imposto Seletivo (tag: imposto/IS/cClassTribIS)
                    Nota: Implementação Futura
                    Se informado grupo do Imposto Seletivo (grupo: imposto/IS, id: UB01):
                       - cClassTribIS (tag: imposto/IS/cClassTribIS) não existe.
                    Observação: Consultar a tabela cClassTribIS, aba cClassIS.
 UB03-20    55/65   Se informado grupo do Imposto Seletivo (grupo: imposto/IS, id: UB01):                        Obrig. 1017 Rejeição: cClassTribIS fora de vigência na data de
                       - cClassTribIS (tag: imposto/IS/cClassTribIS) fora de vigência na data de emissão (tag:               emissão [nItem: 999]
                         dhEmi).
                    Exceção: Não se aplica aos casos abaixo quando referenciarem NF-e/NFC-e emitida em
                         mês em que o cClassTribIS informado estava vigente. Considerar ano e mês da
                         chave de acesso da nota referenciada no cabeçalho (grupo NFref, id: BA01) ou no
                         item (grupo DFeReferenciado, id: VC01):
                       - Nota de Devolução de Mercadoria (tag: finNFe=4);
                       - ou Nota Complementar (tag: finNFe=2);
                       - ou Nota de Crédito do tipo “01-Multa e Juros” (tag: tpNFCredito=01);
                       - ou Nota de Crédito do tipo “03-Retorno por Recusa Total na Entrega ou por Não
                         Localização do Destinatário na Tentativa de Entrega” (tag: tpNFCredito=03);
                       - ou Nota de Crédito do tipo “04-Redução de valores” (tag: tpNFCredito=04);
                       - ou Nota de Crédito do tipo “06-Retorno por Recusa Parcial na Entrega” (tag:
                         tpNFCredito=06);
                       - ou Nota de Débito do tipo “04-Multa e Juros” (tag: tpNFDebito=04);
                       - ou Nota de Débito do tipo “09-Retorno por Recusa Parcial na Entrega” (tag:
                         tpNFDebito=09);
                    Observação: Consultar a tabela cClassTribIS, aba cClassIS.
 UB05-10    55/65   -Valor da Base de cálculo do Imposto Seletivo (vBCIS) deve ser igual ao somatório de:        Obrig 1103 Rejeição: Valor da Base de cálculo do Imposto Seletivo
                     (+) vProd                                                                                              difere do somatório dos valores que a compõem [nItem:
                     (+) vServ                                                                                              999]
                     (+) vFrete
                     (+) vSeg
                     (+) vOutro
                     (+) vII
                     (-) vDesc
                     (-) vPIS
                     (-) vCOFINS
                     (-) vICMS
                     (-) vICMSUFDest
                     (-) vFCP
                     (-) vFCPUFDest

 Campo     Modelo                                       Regra de Validação                                        Aplic. Msg                        Descrição Erro
                     (-) vICMSMono
                     (-) vISSQN
                    Exceção 1: Não subtrair o valor do PIS por Substituição Tributária (PIST/vPIS) quando
                    compor o valor total da NF-e (se indSomaPISST=1);
                    Exceção 2: Não subtrair o valor do COFINS por Substituição Tributária
                    (COFINSST/vCOFINS) quando compor o valor total da NF-e (se indSomaCOFINSST=1).
                    Nota: Implementação Futura.
 UB06-10    55/65   Se CSTIS informado exigir grupo do Imposto Seletivo e exigir a alíquota (tag: pIS)            Obrig. 1016 Rejeição: CST do Imposto Seletivo obriga informação
                    diferente de Zero, mas informada alíquota (tag: pIS) do imposto seletivo igual a zero. (tag:              de alíquota de Imposto Seletivo [nItem: 999]
                    imposto/IS/pIS)
                    Nota: Implementação Futura
 UB07-10    55/65   Se CSTIS informado exigir grupo do Imposto Seletivo e exigir a alíquota específica (tag: Obrig. 1017 Rejeição: Obrigatório informação de alíquota específica
                    imposto/IS/pISEspec) diferente de Zero e NCM do item for 2401, 2402, 2403, 2404, 2203,                    de Imposto Seletivo [nItem: 999]
                    2204, 2205, 2206, 2208.
                    Nota: Implementação Futura.
 UB08-10    55/65   Se CSTIS informado exigir grupo do Imposto Seletivo (grupo: imposto/IS) e unidade Obrig 1018 Rejeição: Unidade tributável (uTrib) e Quantidade
                    tributável (tag: imposto/IS/uTrib) e quantidade tributável (tag: imposto/IS/qTrib) não                    tributável (qTrib) do imposto seletivo não informados
                    informadas ou iguais a zero.                                                                              [nItem: 999]
                    Nota: Implementação Futura
 UB11-10    55/65   Se informado imposto seletivo (tag: imposto/IS):                                              Obrig 1019 Rejeição: Valor do Imposto Seletivo difere do calculado
                        Valor do IS (vIS) = BC (tag: vBCIS) * (Alq (tag: pIS) / 100)                                          [nItem: 999]
                    Observação 1: Se informada alíquota específica (tag: IS/pISEspec):
                        Valor do IS (vIS) = BC (tag: vBCIS) * (Alq (tag: pIS) / 100) + qtd (tag: IS/qTrib) * (Alq
                    (tag: IS/pISEspec) / 100)
                    Observação 2: Aceitar uma tolerância de 0,01 a mais ou a menos.
                    Nota: Implementação Futura.

Grupo W03. Total da NF-e - IBS / CBS / IS
 Campo Modelo                                      Regra de Validação                                         Aplic. Msg                      Descrição Erro
 W31-10 55/65 Se grupo de totais do IS (tag: total/ISTot) informado:                                          Obrig. 1073 Rejeição: Total de Imposto Seletivo informado
                 - Nenhum item possui Imposto Seletivo informado                                                          indevidamente
 W31-20 55/65 Se grupo de totais do IS (tag: total/ISTot) não informado:                                      Obrig. 1117 Rejeição: Total de Imposto Seletivo não informado
                - Pelo menos um item possui Imposto Seletivo informado
 W33-10 55/65 O total do Imposto Seletivo (tag: total/ISTot/vIS) deverá ser a soma dos campos vIS             Obrig. 1075 Rejeição: Total do Imposto Seletivo difere da soma dos
              informados nos itens (tag: det/imposto/IS/gIS/vIS).                                                         itens
              Nota: Implementação Futura.
```
