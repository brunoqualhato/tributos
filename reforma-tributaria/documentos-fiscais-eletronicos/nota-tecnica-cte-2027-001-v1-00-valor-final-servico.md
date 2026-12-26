---
titulo: "Nota Técnica CT-e nº 2027.001, versão 1.00, de 24 de dezembro de 2026 (Valor Final do Serviço)"
esfera: "Federal"
orgao: "Secretaria Especial da Receita Federal do Brasil / ENCAT - CONFAZ"
tipo: "Nota Técnica"
numero: "2027.001"
data: "2026-12-24"
ano: "2026"
tema_tributario: "Reforma Tributária e Transição"
tributos_afetados: ["IBS", "CBS", "Simples Nacional"]
situacao: "Em vigor"
revogada: false
fonte: "https://www.cte.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=Y0nErnoZpsg="
ementa: "Divulga a criação de campos para o valor final do serviço (preço final) no CT-e, no CT-e Simplificado e no CT-e OS, estendendo o conceito de valor líquido e final aos componentes da prestação."
data_consulta: "2026-12-26"
versao_texto: "Versão 1.00 (PDF oficial, 24/12/2026)"
---

# Nota Técnica CT-e nº 2027.001, versão 1.00, de 24 de dezembro de 2026 (Valor Final do Serviço)

> **Nota editorial.** Texto extraído da camada de texto do PDF oficial da Nota Técnica 2027.001, versão 1.00, divulgado no Portal Nacional do CT-e (7 páginas), consultado em 26/12/2026. A data do documento (24/12/2026) é a de publicação da versão, lida na lista de Notas Técnicas do portal. Nenhum Ato Técnico Conjunto do acervo fixa esta versão. Foram removidos a capa, o sumário, os cabeçalhos e rodapés repetidos e a numeração de página. Os 8 títulos de primeiro nível do sumário viraram seções e o texto de cada uma, com os quadros e os leiautes, ficou em bloco de texto que mantém as colunas do PDF. Figuras e imagens do PDF não foram convertidas. Em caso de dúvida, prevalece o PDF. O portal só entrega o PDF com cookie de sessão; o link da fonte é a página de lista de Notas Técnicas, onde a versão consta como "Publicada em 24/12/2026". Complementa a NT CT-e 2026.004 (`reforma-tributaria/documentos-fiscais-eletronicos/nota-tecnica-cte-2026-004-v1-02-reforma-tributaria.md`), que criou os campos de valor líquido do serviço (vTPrestLiq). Na lista do portal também foi publicada uma NT BP-e 2027.001 v1.00, de outro documento fiscal, que não integra o acervo.

## Histórico de Alterações / Cronograma

```text
  Versão                           Histórico de atualizações                         Implantação   Implantação
                                                                                        Teste       Produção
   1.00     Criação dos campos de Valor Final da Prestação e valor Líquido e Final   08/02/2027    01/03/2027
            dos componentes

            Limitação para CTe complementar alcançar um complemento por vez
   1.00     Postergação RTC março/27                                                      -        01/01/2027

IMPORTANTE: Em virtude da prorrogação do prazo de implantação da reforma tributária para 01 de
março de 2027, todas as regras de validação que consideram alíquotas para IBS e CBS, passam a
aceitar no ambiente de produção os valores de alíquotas definidos para 2026 e 2027 (conforme já
praticado em homologação). Neste sentido até 28 de fevereiro de 2027 23h59 min o sistema aceitará
a seguinte validação:

          A alíquota de CBS poderá ser informada com 0.9 ou 10.40

          A alíquota de IBS UF poderá ser informada com 0.1 ou 0.05

          A alíquota de IBS Mun poderá ser informada com 0.0 ou 0.05

OBSERVAÇÃO: As alíquotas acima poderão ser informadas durante o período de transição
exclusivamente para fins de testes e validação dos sistemas, não implicando efetiva tributação
das operações, devendo os respectivos valores de IBS e CBS não compor o valor a pagar
nem ser cobrados ou repassados ao adquirente.

O campo vTotDFe, durante este período não deverá somar IBS e CBS, a regra de validação
do vTotDFe deverá manter a redação de 2026 até 28 de fevereiro de 2027 23:59.
```

## 1 Resumo

```text
Esta Nota Técnica cria campos para que a CTe, CTe Simplificado e CTeOS demonstrem o valor final do serviço: o valor do
serviço com os tributos embutidos no preço e com o IBS e a CBS devidos na prestação do serviço.

A NT 2026.004 criou os campos de valor líquido (vTPrestLiq), que representam o valor do serviço sem tributos. Como o IBS
e a CBS são calculados por fora e não integram o vTPrest, nenhum campo do leiaute antigo demonstrava o valor do serviço
com todos esses tributos.

Esta Nota Técnica cria o conceito do vTPrestFinal e estende esse conceito de valor líquido e valor final aos campos dos
componentes da prestação do serviço, trazendo mais transparência para o tomador do serviço.

Os campos novos não alteram o conteúdo dos campos existentes, a forma de cálculo do vTPrest, as bases de cálculo e os
valores destacados.
```

## 2 Demonstração da formação do preço do serviço

```text
Com os campos desta Nota Técnica, o DFe passa a demonstrar a formação do preço em três níveis:
            Nível           Total Serviço                               Conteúdo                                  Origem
 1. Valor líquido            vTPrestLiq       Valor do serviço sem tributos.                                    NT 2026.004
                                              Valor do serviço com os tributos considerados na
 2. Valor bruto                vTPrest        formação do preço, por exemplo ICMS, porém sem o IBS e                MOC
                                              a CBS.
                                              Valor bruto acrescido do IBS e da CBS da própria
 3. Valor final             vTPrestFinal                                                                          Esta NT
                                              prestação atribuídos ao serviço.

        •     vTPrest − vTPrestLiq: tributos considerados na formação do valor bruto, por exemplo ICMS.
        •     vTPrestFinal − vTPrest: IBS e CBS da própria prestação atribuídos ao serviço.

Os mesmos três níveis se aplicam ao valor a receber, com valor líquido (vRecLiq), valor bruto (vRec) e valor final (vRecFinal),
e aos componentes da prestação, com valor líquido (vCompLiq), valor bruto (vComp) e valor final (vCompFinal).
```

## 3 Simples Nacional e MEI

```text
O regime é identificado pelos campos CRT e tpRegimeIBSCBS do emitente (NT 2026.005):
            CRT / tpRegimeIBSCBS                           Situação                                   Tratamento no valor final
                                                                                    O IBS e a CBS apurados pelo Simples Nacional já são
 CRT = 1, sem tpRegimeIBSCBS              Simples Nacional sem regime regular       considerados na formação do preço e não são adicionados
                                                                                    novamente aos valores finais.
                                                                                    Os valores de IBS e CBS devidos no regime regular devem ser
 CRT = 1, tpRegimeIBSCBS = 1              Simples Nacional com regime regular       considerados na formação dos valores finais, com distribuição
                                                                                    entre produto, desconto e despesas acessórias.
                                                                                    O IBS é apurado pelo regime regular e suas parcelas devem
                                                                                    integrar os respectivos valores finais. A CBS apurada pelo
 CRT = 2, sem tpRegimeIBSCBS              Excesso de sublimite sem regime regular
                                                                                    Simples Nacional já é considerada na formação do preço e não
                                                                                    deve ser adicionada novamente.
                                                                                    O IBS e a CBS são apurados pelo regime regular. As parcelas
 CRT = 2 e tpRegimeIBSCBS = 1             Excesso de sublimite com regime regular   correspondentes devem integrar os valores finais do produto,
                                                                                    do desconto e das despesas acessórias.
                                                                                    As parcelas de IBS e CBS devidas no regime regular e que
 CRT = 3, sem tpRegimeIBSCBS              Regime normal                             componham o valor da operação integram os respectivos
                                                                                    valores finais.
                                          Regime normal com opção pendente pelo     Enquanto perdurar a condição de opção pendente, aplica-se o
 CRT = 3, tpRegimeIBSCBS = 2              Simples Nacional (CRT 1), sem regime      tratamento do regime regular. As parcelas de IBS e CBS
                                          regular                                   destacadas no regime regular integram os valores finais.
                                          Regime normal com opção pendente pelo
                                                                                    Aplica-se o tratamento do regime regular, considerando as
 CRT = 3, tpRegimeIBSCBS = 3              Simples Nacional (CRT 2), sem regime
                                                                                    parcelas de IBS e CBS destacadas na operação.
                                          regular

               CRT / tpRegimeIBSCBS                          Situação                                     Tratamento no valor final
                                                                                       Aplicam-se as regras do regime regular. As parcelas de IBS e CBS
                                             Regime normal com opção pendente pelo
     CRT = 3 e tpRegimeIBSCBS = 4                                                      devidas na operação integram os respectivos campos de valor
                                             Simples, com regime regular
                                                                                       final.
                                                                                       Como não há preenchimento do grupo IBSCBS, não há valores
                                                                                       de IBS e CBS a acrescentar separadamente aos campos de valor
     CRT = 4                                 Microempreendedor Individual (MEI)
                                                                                       final. Os valores informados nos campos fiscais são preservados,
                                                                                       ressalvados outros tributos que devam compor o valor do item.
```

## 4 Alteração no Leiaute do CTe

```text
   CTe e CTeOS
 #         Campo                        Ele   Pai                         Tipo   Ocor.   Tam.       Descrição/Observação
 ...      vPrest                        G     infCte                      -      1-1     -          Valores da Prestação de Serviço

          vTPrest                       E     vPrest                      N      1-1     13v2       Valor Total da Prestação do Serviço

          vTPrestLiq                    E     vPrest                      N      0-1     13v2       Valor Líquido total da Prestação SEM tributos

          vTPrestFinal                  E     vPrest                      N      0-1     13v2       Valor bruto total da Prestação acrescido de IBS e CBS

          vRec                          E     vPrest                      N      1-1     13v2       Valor a Receber

          vRecLiq                       E     vPrest                      N      0-1     13v2       Valor a Receber sem tributos

          vRecFinal                     E     vPrest                      N      0-1     13v2       Valor a Receber acrescido de IBS e CBS

          Comp                          G     vPrest                      -      0..n               Componentes do valor da prestação

          xNome                         E     Comp                        C      1-1     15         Nome do componente

          vComp                         E     Comp                        N      1-1     13v2       Valor do componente

          vCompLiq                      E     Comp                        N      0-1     13v2       Valor do componente sem tributos

          vCompFinal                    E     Comp                        N      0-1     13v2       Valor do componente bruto acrescido de IBS e CBS
                                                                                                    Observação: adicionar o valor de IBS e CBS que compete a
                                                                                                    cada componente

   CTeSimp
 #         Campo                        Ele   Pai                         Tipo   Ocor.   Tam.       Descrição/Observação
 ...      det                           G     infCte                      -      1-999   -          Detalhamento das entregas / prestações do CTe
                                                                                                    Simplificado
 ...

          vPrest                        E     det                         N      1-1     13v2       Valor da Prestação do Serviço

          vPrestLiq                     E     det                         det    0-1     13v2       Valor Líquido da Prestação SEM tributos

          vPrestFinal                   E     det                         det    0-1     13v2       Valor bruto total da Prestação acrescido de IBS e CBS

          vRec                          E     det                         det    1-1     13v2       Valor a Receber

          vRecLiq                       E     det                         det    0-1     13v2       Valor a Receber sem tributos

          vRecFinal                     E     det                         det    0-1     13v2       Valor a Receber acrescido de IBS e CBS

          Comp                          G     det                         -      0..n               Componentes do valor da prestação

          xNome                         E     Comp                        C      1-1     15         Nome do componente

          vComp                         E     Comp                        N      1-1     13v2       Valor do componente

          vCompLiq                      E     Comp                        N      0-1     13v2       Valor do componente sem tributos

          vCompFinal                    E     Comp                        N      0-1     13v2       Valor do componente bruto acrescido de IBS e CBS

     Grupo Totais do CTe Simplificado
   #       Campo                    Ele    Pai                           Tipo   Ocor.    Tam.            Descrição/Observação
   ...   total                      G      infCte                        -       1-1      -              Valores totais do CTe

         vTPrest                    E      total                         N      1-1      13v2            Valor Total da Prestação do Serviço

         vTPrestLiq                 E      total                         N      0-1      13v2            Valor Total Líquido da Prestação do Serviço sem tributos

         vTPrestFinal               E      total                         N      0-1      13v2            Valor Total Bruto da Prestação do Serviço acrescido de IBS
                                                                                                         e CBS
         vTRec                      E      total                         N      1-1      13v2            Valor total a Receber

         vTRecLiq                   E      total                         N       0-1      13v2           Valor total a Receber sem tributos

         vTRecFinal                 E      total                         N      0-1      13v2            Valor total a Receber acrescido de IBS e CBS

     Validações do CTe Simplificado
Regra de Validação                                                    Aplic.     cStat        Efeito       Mensagem
Se informado pelo menos em uma viagem o vPrestFinal (tag:             Obrig.     1113         Rej.         Rejeição: Total Final da prestação deve ser
det\vPrestFinal), o campo Total Final da prestação deverá ser                                              informado
informado. (tag:total\vTPrestFinal).
Total Final da Prestação (tag: total\vTPrestFinal) difere do          Obrig.     1114         Rej.         Rejeição: Total Final da prestação difere do
somatório do valor final da prestação declarada nos itens                                                  somatório dos itens
(vPrestFinal).
Se informado pelo menos em uma viagem o vRecLiq (tag:                 Obrig.     1115         Rej.         Rejeição: Total Líquido a receber deve ser informado
det\vRecLiq), o campo Total líquido a receber sem tributos deverá
ser informado. (tag:total\vTRecLiq).
Total Líquido a Receber sem tributos (tag: total\vTRecLiq) difere     Obrig.     1116         Rej.         Rejeição: Total Líquido a receber difere do
do somatório do valor líquido a receber declarada nos itens                                                somatório dos itens
(vRecLiq).
Se informado pelo menos em uma viagem o vRecFinal (tag:               Obrig.     1117         Rej.         Rejeição: Total Final a receber deve ser informado
det\vRecFinal), o campo Total Final a receber deverá ser
informado. (tag:total\vTRecFinal).
Total Final a Receber (tag: total\vTRecFinal) difere do somatório     Obrig.     1118         Rej.         Rejeição: Total Final a receber difere do somatório
do valor final a receber declarada nos itens (vRecFinal).                                                  dos itens
```

## 5 Alteração no CTe Complementar

```text
     O CTe do tipo complemento de valores passa a limitar em apenas um CTe referenciado para o complemento.
     Validações do CTe (mod57) e CTeOS (mod 67)
Regra de Validação                                                    Aplic.     cStat        Efeito       Mensagem
Se Tipo do CTe = 1 (Complementar):                                    Obrig.     1119         Rej.         Rejeição: Permitido informar apenas um CTe
 Rejeitar se informado mais de uma ocorrência do grupo de CTe                                              complementado no CTe Complementar
complementado (infCteComp)

     Revogada RV do SN (NT 2026.005)
Regra de Validação                                                  Aplic.      cStat    Efeit         Mensagem
                                                                                         o
Se Tipo do CTe=1 (Complementar) e emitente com CRT                  Obrig.      909      Rej.          Rejeição: As chaves de acesso de todos os CTes
1=Simples Nacional OU 2 = Simples Nacional, excesso sublimite                                          complementados devem corresponder ao mesmo
de receita bruta OU 3 = Regime Normal com indicador de SN                                              período (ano e mês).
Pendente (tag tpRegimeIBSCBS = 2) OU CRT 4=Simples Nacional
- Microempreendedor Individual – MEI:

Quando Informados múltiplos CTes para serem
complementados
- Chaves de acesso dos CTes complementados com ano e mês
de emissão diferentes.

     Regra Obsoleta (CTe e CTeOS)
Regra de Validação                                                    Aplic.     cStat        Efeito       Mensagem
Se Tipo do CTe=1 (Complementar) e informados múltiplos CTe            Obrig.     907          Rej.         Rejeição: CTe complementado não pode estar
para serem complementados:                                                                                 repetido no mesmo CTe Complementar.
A chave de acesso do CTe complementada não pode estar
repetida no CTe complementar.
```

## 6 Regra do valor total do DFe

```text
Regra de Validação                                             Aplic.      cStat         Efeito      Mensagem
O total geral do DFe deverá ser INFORMADO com a soma           Obrig.      365          Rej.       Rejeição: Total do DFe inválido
do total da prestação + IBS + CBS

vTotDFe = vPrest/vTPrest + gIBSCBS/vIBS + gCBS/vCBS

Exceção: Até 01/03/2027 não somar IBS e CBS, usando a
fórmula:
vTotDFe = vPrest/vTPrest
```

## 7 Ajuste no prazo da Regra de Compras Governamentais

```text
Regra de Validação                                                                   Aplic.        cStat        Efeito       Mensagem
Se informado o grupo de informações de compra governamental                          Obrig.        347          Rej.         Rejeição: DFe de compra governamental
(grupo:ide\gCompraGov) e tipo do Ente (gCompraGov\tpEntGov)                                                                  e alíquota dos outros entes diferentes
diferente de 5 e 6, o DFe de compra governamental deve ter alíquota de                                                       de zero.
outros entes igual a zero.
De 01 de março de 2027 até 2032
Para compra da união (tag: tpEnteGov = 1):
•     Alíquota do IBS da UF (tag: pIBSUF) deve ser igual a zero.
•     Alíquota do IBS do Município (tag: pIBSMun) deve ser igual a zero.
Para compra estadual (tag: tpEnteGov = 2):
      •     Alíquota do IBS do Município (tag: pIBSMun) deve ser igual a zero.
Para compra do DF (tag: tpEnteGov = 3)
      •     Alíquota do IBS do Município (tag: pIBSMun) deve ser igual a zero.
Para compra municipal (tag: tpEnte = 4)
      •     Alíquota do IBS da UF (tag: pIBSUF) deve ser igual a zero.
A partir de 2033:
Para compra da união (tag: tpEnteGov = 1):
      •     Alíquota do IBS da UF (tag: pIBSUF) deve ser igual a zero.
      •     Alíquota do IBS do Município (tag: pIBSMun) deve ser igual a zero.
Para compra estadual (tag: tpEnteGov = 2):
      •     Alíquota do IBS do Município (tag: pIBSMun) deve ser igual a zero.
      •     Alíquota do CBS (tag: pCBS) deve ser igual a zero.
Para compra do DF (tag: tpEnteGov = 3)
      •     Alíquota do IBS do Município (tag: pIBSMun) deve ser igual a zero.
      •     Alíquota do CBS (tag: pCBS) deve ser igual a zero.
Para compra municipal (tag: tpEnte = 4)
      •     Alíquota do IBS da UF (tag: pIBSUF) deve ser igual a zero.
      •     Alíquota do CBS (tag: pCBS) deve ser igual a zero.
```
