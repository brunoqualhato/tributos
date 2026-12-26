---
titulo: "Nota Técnica NF-e/NFC-e nº 2026.012, versão 1.00, de 23 de dezembro de 2026 (Valor Final do Produto - Preço de Gôndola)"
esfera: "Federal"
orgao: "Secretaria Especial da Receita Federal do Brasil / ENCAT - CONFAZ"
tipo: "Nota Técnica"
numero: "2026.012"
data: "2026-12-23"
ano: "2026"
tema_tributario: "Reforma Tributária e Transição"
tributos_afetados: ["IBS", "CBS", "Imposto Seletivo"]
situacao: "Em vigor"
revogada: false
fonte: "https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=04BIflQt1aY="
ementa: "Divulga a criação de campos para o valor final do produto (preço de gôndola) na NF-e e na NFC-e, já com os tributos embutidos no preço e com IBS, CBS e Imposto Seletivo, e estende o conceito de valor líquido ao desconto e às despesas acessórias."
data_consulta: "2026-12-26"
versao_texto: "Versão 1.00 (PDF oficial, 23/12/2026)"
---

# Nota Técnica NF-e/NFC-e nº 2026.012, versão 1.00, de 23 de dezembro de 2026 (Valor Final do Produto - Preço de Gôndola)

> **Nota editorial.** Texto extraído da camada de texto do PDF oficial da Nota Técnica 2026.012, versão 1.00, divulgado no Portal Nacional da NF-e (12 páginas), consultado em 26/12/2026. A data do documento (23/12/2026) é a de publicação da versão, lida na lista de Notas Técnicas do portal. Nenhum Ato Técnico Conjunto do acervo fixa esta versão. Foram removidos a capa, o sumário, os cabeçalhos e rodapés repetidos e a numeração de página. Os 9 títulos de primeiro nível do sumário viraram seções e o texto de cada uma, com os quadros e os leiautes, ficou em bloco de texto que mantém as colunas do PDF. Figuras e imagens do PDF não foram convertidas. Em caso de dúvida, prevalece o PDF. O portal só entrega o PDF com cookie de sessão; o link da fonte é a página de lista de Notas Técnicas, onde a versão consta como "Publicada em 23/12/2026". Complementa a NT 2026.008 (`reforma-tributaria/documentos-fiscais-eletronicos/nota-tecnica-nfe-2026-008-v1-02-valor-liquido-produto.md`), que criou os campos de valor líquido do produto (vUnComLiq e vProdLiq), e a NT 2025.002 (`reforma-tributaria/documentos-fiscais-eletronicos/nota-tecnica-nfe-2025-002-v1-62-leiaute-ibs-cbs-is.md`).

## Controle de Versões

```text
Versão          Publicação           Descrição

 1.00          Dezembro/2026         Publicação inicial.
```

## Histórico de Alterações / Cronograma

```text
Versão                              Histórico de atualizações                            Implantação   Implantação
                                                                                            Teste       Produção
 1.00     - Criação da sequência I11d (Valor Final do Produto), com os campos            25/01/2027    15/03/2027
          vUnComFinal (I11e) e vProdFinal (I11f), e do total vProdFinalTot (W01b).
          - Valores líquidos e finais do desconto e das despesas acessórias (vDescLiq,
          vFreteLiq, vSegLiq, vOutroLiq, vDescFinal, vFreteFinal, vSegFinal e
          vOutroFinal).
          - Implantação das regras de validação relativas à consistência dos valores
          informados, incluindo a verificação da composição dos campos e dos
          respectivos somatórios.
 1.00     Implantação das regras de validação relativas à obrigatoriedade de             15/03/2027    05/04/2027
          preenchimento dos novos campos de valores finais do produto, do desconto e
          das despesas acessórias: I11d-30, I15c-20, I16c-20, I17.3-20 eI17h-20
```

## 1 Resumo

```text
Esta Nota Técnica cria campos para que a NF-e e a NFC-e demonstrem o valor final do produto: o
valor do produto com os tributos embutidos no preço e com o IBS, a CBS e o Imposto Seletivo (IS)
devidos na operação e atribuídos ao produto. No varejo, esse valor corresponde ao preço anunciado
na etiqueta ou na gôndola.
A NT 2026.008 criou os campos de valor líquido (vUnComLiq e vProdLiq), que representam o valor do
produto sem tributos. Como o IBS e a CBS são calculados por fora e não integram o vProd, nenhum
campo do leiaute antigo demonstrava o valor do produto com todos esses tributos.
Esta Nota Técnica estende o conceito de valor líquido ao desconto e às despesas acessórias, com os
campos vDescLiq, vFreteLiq, vSegLiq e vOutroLiq. Os campos líquidos e finais do desconto e das
despesas acessórias são informados junto aos respectivos campos originais (vDesc, vFrete, vSeg e
vOutro), da mesma forma que o vProdLiq acompanha o vProd.
Nas operações que não representam venda (remessas, transferências e similares), o valor final é
informação fiscal de composição do valor do item, e não preço ofertado ao adquirente.
Do mesmo modo, os campos vDescFinal, vFreteFinal, vSegFinal e vOutroFinal demonstram o
desconto e as despesas acessórias com o IBS, a CBS e o IS que lhes correspondem. No varejo, eles
reproduzem os valores comerciais (desconto concedido, frete, seguro e outras despesas cobrados do
adquirente), de modo que o documento demonstre, linha a linha, os valores anunciados.
Os campos novos não alteram o conteúdo dos campos existentes (vProd, vDesc, vFrete, vSeg,
vOutro), a forma de cálculo do vItem, as bases de cálculo e os valores destacados.
```

## 2 Visão Geral

```text
2.1 Demonstração da formação do preço do item
Com os campos desta Nota Técnica, cada item passa a demonstrar a formação do preço em três
níveis:
          Nível          Unitário      Total do item                            Conteúdo                            Origem
 1. Valor líquido       vUnComLiq         vProdLiq      Valor do produto sem tributos.                            NT 2026.008
                                                        Valor do produto com os tributos considerados na
 2. Valor bruto          vUnCom            vProd        formação do preço, por exemplo ICMS, porém sem o IBS,        MOC
                                                        a CBS e o IS da própria operação.
                                                        Valor bruto acrescido do IBS, da CBS e do IS da própria
 3. Valor final        vUnComFinal       vProdFinal                                                                 Esta NT
                                                        operação atribuídos ao produto.

   • vProd − vProdLiq: tributos considerados na formação do valor bruto, por exemplo ICMS.
   • vProdFinal − vProd: IBS, CBS e IS da própria operação atribuídos ao produto.
Observação: O valor final do produto não inclui tributos cobrados separadamente do preço (IPI, ICMS-
ST, FCP-ST), nem desconto e despesas acessórias, que têm valores finais próprios.
Os mesmos três níveis se aplicam ao desconto e às despesas acessórias: valor líquido (vDescLiq,
vFreteLiq, vSegLiq e vOutroLiq), valor bruto (vDesc, vFrete, vSeg e vOutro) e valor final (vDescFinal,
vFreteFinal, vSegFinal e vOutroFinal).
```

## 3 Histórico das alterações

```text
3.1 Versão 1.00
Esta Nota Técnica cria campos para demonstrar, no item da NF-e e da NFC-e, o valor final do produto
com o ICMS, o IBS, a CBS e o IS (preço de gôndola).
        1. Novos campos: sequência I11d – Valor Final do Produto, com vUnComFinal (I11e) e
           vProdFinal (I11f); junto a cada campo original, os valores líquido e final do frete (vFreteLiq –
           I15b e vFreteFinal – I15c), do seguro (vSegLiq – I16b e vSegFinal – I16c), do desconto
           (vDescLiq – I17.2 e vDescFinal – I17.3) e das outras despesas (vOutroLiq – I17g e vOutroFinal

           – I17h); e, no grupo de totais, vProdFinalTot (W01b) e os totais líquidos e finais do desconto e
           das despesas acessórias (W01c a W01j).
        2. Regras de validação: novas regras dos grupos I e W.
```

## 4 Formação do valor final

```text
4.1 Regra geral
        •   Varejo com preço anunciado: os campos finais são os valores anunciados ao consumidor:
            vUnComFinal é o preço da etiqueta; vProdFinal é o preço × quantidade; vDescFinal,
            vFreteFinal, vSegFinal e vOutroFinal são o desconto, o frete, o seguro e as outras despesas
            anunciados. Vale também com desconto integral.
        •   Campos existentes inalterados: vProd, vDesc, vFrete, vSeg e vOutro preservam seu significado
            fiscal. O cálculo do vItem permanece conforme as regras aplicáveis, inclusive as exceções
            relativas ao período de emissão e ao regime tributário.
        •   Tributos por quantidade: o IS específico e as parcelas de IBS e CBS incidentes sobre ele, bem
            como o IBS e a CBS monofásicos que componham o valor do item, são atribuídos ao produto,
            sem rateio entre desconto e despesas acessórias.
4.2 Valores finais do desconto e das despesas acessórias
No varejo, o desconto concedido e o frete, o seguro e as outras despesas cobradas do adquirente são
anunciados com o IBS, a CBS e o IS incluídos, enquanto o vDesc, o vFrete, o vSeg e o vOutro são
valores sem esses tributos, como o vProd.
Os valores do IBS, da CBS e do IS da própria operação não devem ser incorporados aos campos
existentes (vProd, vDesc, vFrete, vSeg e vOutro), pelos seguintes motivos:
        •   Duplicidade na composição dos valores: os valores do IBS, da CBS e do IS já são
            informados em campos próprios e considerados na composição do valor total do item (vItem),
            conforme as regras aplicáveis. Sua inclusão também nos campos vProd, vFrete, vSeg e vOutro
            provocaria a duplicidade desses tributos no cálculo do total da operação, exigindo alterações
            nas regras de totalização e validação para evitar essa situação;
        •   Preservação do significado dos campos: permitir que os mesmos campos sejam
            preenchidos ora com os novos tributos incluídos, ora sem esses tributos, criaria interpretações
            distintas para uma mesma informação fiscal. Sem uma identificação específica, os sistemas
            receptores não conseguiriam determinar, de forma inequívoca, se os valores informados já
            contemplam o IBS, a CBS e o IS, comprometendo a padronização do leiaute e a consistência
            das validações;
        •   Impactos nos sistemas e nas obrigações fiscais: os campos existentes são utilizados em
            diversos processos, como escrituração fiscal, apuração de tributos, composição de bases de
            cálculo e conciliação com outros documentos fiscais eletrônicos. A alteração de seu significado
            exigiria adaptações nesses processos e poderia provocar divergências na interpretação dos
            valores.
Por essas razões, a solução preserva o conteúdo dos campos fiscais existentes e cria campos
específicos para demonstrar os valores finais do produto, do desconto e das despesas
acessórias, incluindo as parcelas correspondentes de IBS, CBS e IS. Dessa forma, mantém-se a
compatibilidade com as regras fiscais e os sistemas existentes, ao mesmo tempo que se permite
demonstrar no documento fiscal os valores efetivamente anunciados e cobrados do adquirente.
Sendo assim, os campos existentes mantêm o conteúdo atual, e cada um passa a ser acompanhado,
logo em seguida no leiaute, pelo respectivo valor líquido e valor final:
                 Campo original                   Valor líquido (sem tributos)          Valor final (com IBS, CBS e IS)
 vFrete (I15)                              vFreteLiq (I15b)                      vFreteFinal (I15c)
 vSeg (I16)                                vSegLiq (I16b)                        vSegFinal (I16c)
 vDesc (I17)                               vDescLiq (I17.2)                      vDescFinal (I17.3)
 vOutro (I17a)                             vOutroLiq (I17g)                      vOutroFinal (I17h)

        •
        Varejo com preço anunciado: os valores finais devem corresponder aos valores comerciais
        efetivamente concedidos ou cobrados, sem acréscimo posterior dos tributos já considerados
        nesses valores.
Totais: vProdFinalTot (W01b), vDescLiqTot (W01c), vDescFinalTot (W01d), vFreteLiqTot (W01e),
vFreteFinalTot (W01f), vSegLiqTot (W01g), vSegFinalTot (W01h), vOutroLiqTot (W01i) e
vOutroFinalTot (W01j) são as somas dos respectivos campos dos itens e são informados quando
algum item informar o campo correspondente. Os campos ausentes nos itens serão considerados
iguais a zero para fins de conferência do somatório.
4.3 Simples Nacional e MEI
O regime é identificado pelos campos CRT e tpRegimeIBSCBS do emitente (NT 2026.005):
            CRT / tpRegimeIBSCBS                   Situação                             Tratamento no valor final
                                                                         O IBS e a CBS apurados pelo Simples Nacional já são
 CRT = 1, sem tpRegimeIBSCBS       Simples Nacional sem regime regular   considerados na formação do preço e não são
                                                                         adicionados novamente aos valores finais.
                                                                         Os valores de IBS e CBS devidos no regime regular devem
                                                                         ser considerados na formação dos valores finais, com
 CRT = 1, tpRegimeIBSCBS = 1       Simples Nacional com regime regular
                                                                         distribuição entre produto, desconto e despesas
                                                                         acessórias.
                                                                         O IBS é apurado pelo regime regular e suas parcelas
                                                                         devem integrar os respectivos valores finais. A CBS
                                   Excesso de sublimite sem regime
 CRT = 2, sem tpRegimeIBSCBS                                             apurada pelo Simples Nacional já é considerada na
                                   regular
                                                                         formação do preço e não deve ser adicionada
                                                                         novamente.
                                                                         O IBS e a CBS são apurados pelo regime regular. As
                                   Excesso de sublimite com regime       parcelas correspondentes devem integrar os valores
 CRT = 2 e tpRegimeIBSCBS = 1
                                   regular                               finais do produto, do desconto e das despesas
                                                                         acessórias.
                                                                         As parcelas de IBS e CBS devidas no regime regular e que
 CRT = 3, sem tpRegimeIBSCBS       Regime normal                         componham o valor da operação integram os respectivos
                                                                         valores finais.
                                                                         Enquanto perdurar a condição de opção pendente,
                                   Regime normal com opção pendente
                                                                         aplica-se o tratamento do regime regular. As parcelas de
 CRT = 3, tpRegimeIBSCBS = 2       pelo Simples Nacional (CRT 1), sem
                                                                         IBS e CBS destacadas no regime regular integram os
                                   regime regular
                                                                         valores finais.
                                   Regime normal com opção pendente
                                                                         Aplica-se o tratamento do regime regular, considerando
 CRT = 3, tpRegimeIBSCBS = 3       pelo Simples Nacional (CRT 2), sem
                                                                         as parcelas de IBS e CBS destacadas na operação.
                                   regime regular
                                                                         Aplicam-se as regras do regime regular. As parcelas de
                                   Regime normal com opção pendente
 CRT = 3 e tpRegimeIBSCBS = 4                                            IBS e CBS devidas na operação integram os respectivos
                                   pelo Simples, com regime regular
                                                                         campos de valor final.
                                                                         Como não há preenchimento do grupo IBSCBS, não há
                                                                         valores de IBS e CBS a acrescentar separadamente aos
 CRT = 4                           Microempreendedor Individual (MEI)    campos de valor final. Os valores informados nos campos
                                                                         fiscais são preservados, ressalvados outros tributos que
                                                                         devam compor o valor do item.

Observação 1: Devoluções e retornos de mercadorias

        •      Nas operações de devolução de mercadorias (finNFe = 4) e de retorno por recusa, o tratamento
               dos campos de valor final deverá observar a tributação da operação original referenciada,
               independentemente do regime tributário do emitente da devolução.
        •      Os valores de IBS, CBS e IS destacados na devolução, quando integrantes da composição do
               vItem, deverão ser considerados nos respectivos campos de valor final do produto, do desconto
               e das despesas acessórias, observadas as quantidades e os valores efetivamente devolvidos.

4.4 Imposto Seletivo e Monofasia
O IS devido na própria operação, independentemente do regime de apuração do IBS e da CBS, deve
integrar os valores finais dos componentes aos quais se refere, observada a forma de incidência (por
valor ou por quantidade).
Na tributação monofásica, serão considerados os valores devidos na própria operação, inclusive os
sujeitos à retenção que componham os respectivos totalizadores do item. Os valores de tributos retidos
anteriormente, meramente informativos, não serão adicionados novamente, evitando duplicidade.
```

## 5 Leiaute

```text
5.1 Grupo I. Produtos e Serviços da NF-e
    #        ID          Campo                                   Descrição                   Ele   Pai     Tipo   Ocor.    Tam.                           Observação
                                                                                                                                    O valor do ICMS faz parte do Valor Total Bruto, exceto
                                                                                                                                    nas notas de importação (NT 2020.005).
   110       I11          vProd        Valor Total Bruto dos Produtos ou Serviços.           E     I01      N      1-1     13v2     Observação: os valores de IBS, CBS e IS da operação não
                                                                                                                                    compõem o vProd, sendo informados em campos
                                                                                                                                    específicos.
  110.01    I11a           -x-         Sequência XML                                         G     I01             0-1
                                       Valor Líquido Unitário do Produto ou Serviço (sem
  110.02    I11b       vUnComLiq                                                             E     I11a     N      1-1    11v0-10
                                       tributos)
  110.03    I11c        vProdLiq       Valor Líquido do Produto ou Serviço (sem tributos)    E     I11a     N      1-1     13v2
                                                                                                                                    Grupo destinado à informação dos valores finais do
  110.04    I11d           -x-         Sequência XML – Valor Final do Produto                G     I01             0-1              produto, considerando as parcelas correspondentes de
                                                                                                                                    IBS, CBS e IS.
                                                                                                                                    Valor unitário com o IBS, a CBS e o IS da operação
  110.05    I11e      vUnComFinal      Valor Unitário Final do Produto ou Serviço            E     I11d     N      1-1    11v0-10
                                                                                                                                    atribuídos ao produto.
                                                                                                                                    No varejo com preço anunciado, é o valor da gôndola
  110.06    I11f       vProdFinal      Valor Final do Produto ou Serviço                     E     I11d     N      1-1     13v2     (vUnComFinal × qCom). Nas operações que não
                                                                                                                                    possuem IBS, CBS e IS, é vProdFinal=vProd.
                                       Demais campos do grupo I, sem alteração (cEANTrib a
    …        …             …
                                       vUnTrib).
   114       I15         vFrete        Valor Total do Frete                                  E     I01      N      0-1     13v2     Campo existente.
  114.01    I15a           -x-         Sequência XML – Valor Líquido e Final do Frete        G     I01             0-1
  114.02    I15b        vFreteLiq      Valor Líquido do Frete (sem tributos)                 E     I15a     N      1-1     13v2     Frete sem tributos, no mesmo conceito do vProdLiq.
  114.03    I15c       vFreteFinal     Valor Final do Frete                                  E     I15a     N      1-1     13v2     Frete com o IBS, a CBS e o IS, quando aplicável.
   115       I16          vSeg         Valor Total do Seguro                                 E     I01      N      0-1     13v2     Campo existente.
  115.01    I16a           -x-         Sequência XML – Valor Líquido e Final do Seguro       G     I01             0-1
  115.02    I16b         vSegLiq       Valor Líquido do Seguro (sem tributos)                E     I16a     N      1-1     13v2     Seguro sem tributos, no mesmo conceito do vProdLiq.
  115.03    I16c        vSegFinal      Valor Final do Seguro                                 E     I16a     N      1-1     13v2     Seguro com o IBS, a CBS e o IS, quando aplicável.
   116       I17          vDesc        Valor do Desconto                                     E     I01      N      0-1     13v2     Campo existente.
  116.01    I17.1          -x-         Sequência XML – Valor Líquido e Final do Desconto     G     I01             0-1
  116.02    I17.2       vDescLiq       Valor Líquido do Desconto (sem tributos)              E     I17.1    N      1-1     13v2     Desconto sem tributos, no mesmo conceito do vProdLiq.
  116.03    I17.3      vDescFinal      Valor Final do Desconto                               E     I17.1    N      1-1     13v2     Desconto com o IBS, a CBS e o IS, quando aplicável.
   116a     I17a         vOutro        Outras despesas acessórias                            E     I01      N      0-1     13v2     Campo existente.
                                       Sequência XML – Valor Líquido e Final das Outras
 116a.01    I17f           -x-                                                               G     I01             0-1
                                       Despesas Acessórias

    #         ID              Campo                                     Descrição                       Ele          Pai     Tipo     Ocor.     Tam.                            Observação
                                              Valor Líquido das Outras Despesas Acessórias (sem                                                          Outras despesas sem tributos, no mesmo conceito do
 116a.02     I17g            vOutroLiq                                                                  E            I17f     N        1-1      13v2
                                              tributos)                                                                                                  vProdLiq.
                                                                                                                                                         Outras despesas com o IBS, a CBS e o IS, quando
 116a.03     I17h           vOutroFinal       Valor Final das Outras Despesas Acessórias                E            I17f     N        1-1      13v2
                                                                                                                                                         aplicável.

5.2 Grupo W. Total da NF-e
    #         ID              Campo                                     Descrição                       Ele          Pai     Tipo     Ocor.     Tam.                            Observação
                                              Valor Total Líquido dos Produtos ou Serviços (sem
   326a      W01a           vProdLiqTot                                                                 E            W01      N        0-1      13v2     NT 2026.008.
                                              tributos)
   326b      W01b       vProdFinalTot         Valor Total Final dos Produtos ou Serviços                E            W01      N        0-1      13v2     Soma do vProdFinal (I11f) dos itens.
   326c      W01c           vDescLiqTot       Valor Total Líquido do Desconto (sem tributos)            E            W01      N        0-1      13v2     Soma do vDescLiq (I17.2) dos itens.
   326d      W01d       vDescFinalTot         Valor Total Final do Desconto                             E            W01      N        0-1      13v2     Soma do vDescFinal (I17.3) dos itens.
   326e      W01e           vFreteLiqTot      Valor Total Líquido do Frete (sem tributos)               E            W01      N        0-1      13v2     Soma do vFreteLiq (I15b) dos itens.
   326f      W01f       vFreteFinalTot        Valor Total Final do Frete                                E            W01      N        0-1      13v2     Soma do vFreteFinal (I15c) dos itens.
   326g      W01g            vSegLiqTot       Valor Total Líquido do Seguro (sem tributos)              E            W01      N        0-1      13v2     Soma do vSegLiq (I16b) dos itens.
   326h      W01h           vSegFinalTot      Valor Total Final do Seguro                               E            W01      N        0-1      13v2     Soma do vSegFinal (I16c) dos itens.
                                              Valor Total Líquido das Outras Despesas Acessórias (sem
   326i      W01i           vOutroLiqTot                                                                E            W01      N        0-1      13v2     Soma do vOutroLiq (I17g) dos itens.
                                              tributos)
   326j      W01j       vOutroFinalTot        Valor Total Final das Outras Despesas Acessórias          E            W01      N        0-1      13v2     Soma do vOutroFinal (I17h) dos itens.
```

## 6 Detalhamento das Regras de Validação – Autorização

```text
6.1 Grupo I. Produtos e Serviços da NF-e
        #          Modelo                                   Regra de Validação                              Aplic.     Msg   Efeito                                 Descrição Erro
                              A partir do início de 05/04/2027, verificar:
   I11d-30          55/65                                                                                Obrig. 1369          Rej.    Rejeição: Valores Finais do Produto não informados [nItem: 999]
                               - Valores finais do produto (vUnComFinal e vProdFinal) não informados.
                              Se finNFe = 1 e informado vProdFinal (id: I11f):
                               - vProdFinal difere de vUnComFinal (id: I11e) × qCom (id: I10)                                         Rejeição: Valor Final do Produto difere do valor unitário final multiplicado
   I11f-10          55/65                                                                                Obrig. 1370          Rej.
                              Observação 1: Arredondamento a duas casas decimais.                                                     pela quantidade [nItem: 999]
                              Observação 2: Aceitar tolerância de 0,01 para mais ou para menos.
                              Se informado vProdFinal (id: I11f), verificar:                                                          Rejeição: Valor Final do Produto menor que o Valor do Produto [nItem:
   I11f-20          55/65                                                                                Obrig. 1371          Rej.
                               - vProdFinal menor que vProd (id: I11).                                                                999]
                              Se informado vFreteLiq (id: I15b) ou vFreteFinal (id: I15c), verificar:
   I15b-10          55/65                                                                                Obrig. 1376          Rej.    Rejeição: Valor do Frete não informado [nItem: 999]
                               - vFrete (id: I15) não informado
                              Se informado vFreteLiq (id: I15b), verificar:
   I15b-20          55/65                                                                                Obrig. 1377          Rej.    Rejeição: Valor líquido do frete maior que valor do frete [nItem: 999]
                               - vFreteLiq maior que vFrete.

      #        Modelo                                  Regra de Validação                          Aplic.   Msg   Efeito                                 Descrição Erro
                         Se informado vFreteFinal (id: I15c), verificar:
   I15c-10      55/65                                                                              Obrig. 1378     Rej.    Rejeição: Valor do frete maior que valor do frete final [nItem: 999]
                          - vFrete maior que vFreteFinal.
                         A partir do início de 05/04/2027, verificar:
   I15c-20      55/65                                                                              Obrig. 1372     Rej.    Rejeição: Valor final do frete não informado [nItem: 999]
                          - vFrete (id: I15) > 0 e vFreteFinal (id: I15c) não informado.
                         Se informado vSegLiq (id: I16b) ou vSegFinal (id: I16c), verificar:
   I16b-10      55/65                                                                              Obrig. 1379     Rej.    Rejeição: Valor do seguro não informado [nItem: 999]
                          - vSeg (id: I16) não informado
                         Se informado vSegLiq (id: I16b), verificar:                                                       Rejeição: Valor líquido do seguro maior que o valor do seguro [nItem:
   I16b-20      55/65                                                                              Obrig. 1380     Rej.
                          - vSegLiq maior que vSeg.                                                                        999]
                         Se informado vSegFinal (id: I16c), verificar:
   I16c-10      55/65                                                                              Obrig. 1381     Rej.    Rejeição: Valor do seguro maior que valor do seguro final [nItem: 999]
                          - vSeg maior que vSegFinal.
                         A partir do início de 05/04/2027, verificar:
   I16c-20      55/65                                                                              Obrig. 1373     Rej.    Rejeição: Valor final do seguro não informado [nItem: 999]
                         - vSeg (id: I16) > 0 e vSegFinal (id: I16c) não informado.
                         Se informado vDescLiq (id: I17.2) ou vDescFinal (id: I17.3), verificar:
   I17.2-10     55/65                                                                              Obrig. 1382     Rej.    Rejeição: Valor do desconto não informado [nItem: 999]
                          - vDesc (id: I17) não informado
                         Se informado vDescLiq (id: I17.2), verificar:                                                     Rejeição: Valor líquido do desconto maior que valor do desconto [nItem:
   I17.2-20     55/65                                                                              Obrig. 1383     Rej.
                          - vDescLiq maior que vDesc.                                                                      999]
                         Se informado vDescFinal (id: I17.3), verificar:                                                   Rejeição: Valor do desconto maior que valor do desconto final [nItem:
   I17.3-10     55/65                                                                              Obrig. 1384     Rej.
                          - vDesc maior que vDescFinal.                                                                    999]
                         A partir do início de 05/04/2027, verificar:
   I17.3-20     55/65                                                                              Obrig. 1374     Rej.    Rejeição: Valor final do desconto não informado [nItem: 999]
                          - vDesc (id: I17) > 0 e vDescFinal (id: I17e) não informado.
                         Se informado vOutroLiq (id: I17g) ou vOutroFinal (id: I17h), verificar:
   I17g-10      55/65                                                                              Obrig. 1385     Rej.    Rejeição: Valor das outras despesas não informadas [nItem: 999]
                          - vOutro (id: I17a) não informado
                         Se informado vOutroLiq (id: I17g), verificar:                                                     Rejeição: Valor líquido das outras despesas maior que valor das outras
   I17g-20      55/65                                                                              Obrig. 1386     Rej.
                          - vOutroLiq maior que vOutro.                                                                    despesas [nItem: 999]
                         Se informado vOutroFinal (id: I17h), verificar:                                                   Rejeição: Valor das outras despesas maiores que o valor finais das outras
   I17h-10      55/65                                                                              Obrig. 1387     Rej.
                          - vOutro maior que vOutroFinal.                                                                  despesas [nItem: 999]
                         A partir do início de 05/04/2027, verificar:                                                      Rejeição: Valor final das outras despesas acessórias não informado
   I17h-20      55/65                                                                              Obrig. 1375     Rej.
                         - vOutro (id: I17a) > 0 e vOutroFinal (id: I17h) não informado.                                   [nItem: 999]

6.2 Grupo W. Total da NF-e
      #        Modelo                                  Regra de Validação                          Aplic.   Msg   Efeito                                 Descrição Erro
                         Se informado vProdFinal (id: I11f) em um dos itens:
  W01b-10       55/65                                                                              Obrig. 1388     Rej.    Rejeição: Total Final dos Produtos não informado
                          - vProdFinalTot (id: W01b) não informado.
                         Se informado vProdFinalTot (id: W01b), verificar:
  W01b-20       55/65                                                                              Obrig. 1389     Rej.    Rejeição: Total Final dos Produtos difere do somatório dos itens
                          - vProdFinalTot difere do somatório do vProdFinal (id: I11f) dos itens
                         Se informado vDescLiq (id: I17.2) em algum item, verificar:
   W01c-10      55/65                                                                              Obrig. 1390     Rej.    Rejeição: Total Líquido dos Descontos não informado
                          - vDescLiqTot (id: W01c) não informado

      #        Modelo                                 Regra de Validação                  Aplic.   Msg   Efeito                                 Descrição Erro
                         Se informado vDescLiqTot (id: W01c), verificar:
   W01c-20      55/65                                                                     Obrig. 1391     Rej.    Rejeição: Total Líquido dos Descontos diferente do somatório dos itens
                          - vDescLiqTot difere do somatório do vDescLiq dos itens
                         Se informado vDescFinal (id: I17.3) em algum item, verificar:
  W01d-10       55/65                                                                     Obrig. 1392     Rej.    Rejeição: Total Final dos Descontos não informado
                          - vDescFinalTot (id: W01d) não informado
                         Se informado vDescFinalTot (id: W01d), verificar:
  W01d-20       55/65                                                                     Obrig. 1393     Rej.    Rejeição: Total Final dos Descontos diferente do somatório dos itens
                          - vDescFinalTot difere do somatório do vDescFinal dos itens
                         Se informado vFreteLiq (id: I15b) em algum item, verificar:
   W01e-10      55/65                                                                     Obrig. 1394     Rej.    Rejeição: Total Líquido dos Fretes não informado
                          - vFreteLiqTot (id: W01e) não informado
                         Se informado vFreteLiqTot (id: W01e), verificar:
   W01e-20      55/65                                                                     Obrig. 1395     Rej.    Rejeição: Total Líquido dos Fretes diferente do somatório dos itens
                          - vFreteLiqTot difere do somatório do vFreteLiq dos itens
                         Se informado vFreteFinal (id: I15c) em algum item, verificar:
   W01f-10      55/65                                                                     Obrig. 1396     Rej.    Rejeição: Total Final dos Fretes não informado
                          - vFreteFinalTot (id: W01f) não informado
                         Se informado vFreteFinalTot (id: W01f), verificar:
   W01f-20      55/65                                                                     Obrig. 1397     Rej.    Rejeição: Total Final dos Fretes diferente do somatório dos itens
                          - vFreteFinalTot difere do somatório do vFreteFinal dos itens
                         Se informado vSegLiq (id: I16b) em algum item, verificar:
   W01g-10      55/65                                                                     Obrig. 1398     Rej.    Rejeição: Total Líquido dos Seguros não informado
                          - vSegLiqTot (id: W01g) não informado
                         Se informado vSegLiqTot (id: W01g), verificar:
   W01g-20      55/65                                                                     Obrig. 1399     Rej.    Rejeição: Total Líquido dos Seguros diferente do somatório dos itens
                          - vSegLiqTot difere do somatório do vSegLiq dos itens.
                         Se informado vSegFinal (id: I16c) em algum item, verificar:
  W01h-10       55/65                                                                     Obrig. 1400     Rej.    Rejeição: Total Final dos Seguros não informado
                          - vSegFinalTot (id: W01h) não informado
                         Se informado vSegFinalTot (id: W01h), verificar:
  W01h-20       55/65                                                                     Obrig. 1401     Rej.    Rejeição: Total Final dos Seguros diferente do somatório dos itens
                          - vSegFinalTot difere do somatório do vSegFinal dos itens.
                         Se informado vOutroLiq (id: I17g) em algum item, verificar:
   W01i-10      55/65                                                                     Obrig. 1402     Rej.    Rejeição: Total Líquido das Outras Despesas não informado
                          - vOutroLiqTot (id: W01i) não informado
                         Se informado vOutroLiqTot (id: W01i), verificar:                                         Rejeição: Total Líquido das Outras Despesas diferente do somatório dos
   W01i-20      55/65                                                                     Obrig. 1403     Rej.
                          - vOutroLiqTot difere do somatório do vOutroLiq dos itens.                              itens
                         Se informado vOutroFinal (id: I17h) em algum item, verificar:
   W01j-10      55/65                                                                     Obrig. 1404     Rej.    Rejeição: Total Final das Outras Despesas não informado
                          - vOutroFinalTot (id: W01j) não informado
                         Se informado vOutroFinalTot (id: W01j), verificar:                                       Rejeição: Total Final das Outras Despesas diferente do somatório dos
   W01j-20      55/65                                                                     Obrig. 1405     Rej.
                          - vOutroFinalTot difere do somatório do vOutroFinal dos itens                           itens
```

## 7 Tabela de Rejeições

```text
Código     Descrição da rejeição
  1369     Rejeição: Valores Finais do Produto não informados [nItem: 999]
  1370     Rejeição: Valor Final do Produto difere do valor unitário final multiplicado pela quantidade [nItem: 999]
  1371     Rejeição: Valor Final do Produto menor que o Valor do Produto [nItem: 999]
  1372     Rejeição: Valor final do frete não informado [nItem: 999]
  1373     Rejeição: Valor final do seguro não informado [nItem: 999]
  1374     Rejeição: Valor final do desconto não informado [nItem: 999]
  1375     Rejeição: Valor final das outras despesas acessórias não informado [nItem: 999]
  1376     Rejeição: Valor do Frete não informado [nItem: 999]
  1377     Rejeição: Valor líquido do frete maior que valor do frete [nItem: 999]
  1378     Rejeição: Valor do frete maior que valor do frete final [nItem: 999]
  1379     Rejeição: Valor do seguro não informado [nItem: 999]
  1380     Rejeição: Valor líquido do seguro maior que o valor do seguro [nItem: 999]
  1381     Rejeição: Valor do seguro maior que valor do seguro final [nItem: 999]
  1382     Rejeição: Valor do desconto não informado [nItem: 999]
  1383     Rejeição: Valor líquido do desconto maior que valor do desconto [nItem: 999]
  1384     Rejeição: Valor do desconto maior que valor do desconto final [nItem: 999]
  1385     Rejeição: Valor das outras despesas não informadas [nItem: 999]
  1386     Rejeição: Valor líquido das outras despesas maior que valor das outras despesas [nItem: 999]
  1387     Rejeição: Valor das outras despesas maiores que o valor finais das outras despesas [nItem: 999]
  1388     Rejeição: Total Final dos Produtos não informado
  1389     Rejeição: Total Final dos Produtos difere do somatório dos itens
  1390     Rejeição: Total Líquido dos Descontos não informado
  1391     Rejeição: Total Líquido dos Descontos diferente do somatório dos itens
  1392     Rejeição: Total Final dos Descontos não informado
  1393     Rejeição: Total Final dos Descontos diferente do somatório dos itens
  1394     Rejeição: Total Líquido dos Fretes não informado
  1395     Rejeição: Total Líquido dos Fretes diferente do somatório dos itens
  1396     Rejeição: Total Final dos Fretes não informado
  1397     Rejeição: Total Final dos Fretes diferente do somatório dos itens
  1398     Rejeição: Total Líquido dos Seguros não informado
  1399     Rejeição: Total Líquido dos Seguros diferente do somatório dos itens
  1400     Rejeição: Total Final dos Seguros não informado
  1401     Rejeição: Total Final dos Seguros diferente do somatório dos itens
  1402     Rejeição: Total Líquido das Outras Despesas não informado
  1403     Rejeição: Total Líquido das Outras Despesas diferente do somatório dos itens
  1404     Rejeição: Total Final das Outras Despesas não informado
  1405     Rejeição: Total Final das Outras Despesas diferente do somatório dos itens
```
