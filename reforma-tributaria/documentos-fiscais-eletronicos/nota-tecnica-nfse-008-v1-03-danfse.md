---
titulo: "Nota Técnica SE/CGNFS-e nº 008, versão 1.03, de 15 de dezembro de 2026 (Especificações técnicas do DANFSe)"
esfera: "Federal"
orgao: "Secretaria-Executiva do Comitê Gestor da Nota Fiscal de Serviço Eletrônica de Padrão Nacional (SE/CGNFS-e)"
tipo: "Nota Técnica SE/CGNFS-e"
numero: "008"
data: "2026-12-15"
ano: "2026"
tema_tributario: "Reforma Tributária e Transição"
tributos_afetados: ["IBS", "CBS", "ISSQN"]
situacao: "Em vigor"
revogada: false
fonte: "https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/rtc/nt-008-se-cgnfse-danfse-20261215-v-1-03-01.pdf/@@display-file/file"
ementa: "Especifica o DANFSe (Documento Auxiliar da Nota Fiscal de Serviço Eletrônica) da NFS-e de padrão nacional, com os campos e o formulário, incluindo as informações de IBS e CBS."
data_consulta: "2026-12-18"
versao_texto: "Versão 1.03 (PDF oficial, 15/12/2026)"
---

# Nota Técnica SE/CGNFS-e nº 008, versão 1.03, de 15 de dezembro de 2026 (Especificações técnicas do DANFSe)

> **Nota editorial.** Texto extraído da camada de texto do PDF oficial da Nota Técnica 008, versão 1.03, divulgado no Portal da NFS-e (gov.br/nfse) (43 páginas), consultado em 18/12/2026. A data do documento (15/12/2026) é a de publicação da versão, lida na capa do PDF. Versão aprovada ou ratificada pelo Ato Técnico Conjunto Sufis/CGIBS nº 15/2026 (`reguladores/rfb/outros-atos/2026/ato-155075-15-2026.md`). Foram removidos a capa, o sumário, os cabeçalhos e rodapés repetidos e a numeração de página. Os 7 títulos de primeiro nível do sumário viraram seções e o texto de cada uma, com os quadros e os leiautes, ficou em bloco de texto que mantém as colunas do PDF. O texto que antecede esses títulos e não consta do sumário ficou em seção própria (Lista de Abreviaturas e Siglas). Figuras e imagens do PDF não foram convertidas. Em caso de dúvida, prevalece o PDF. Sucede a versão 1.02 (14/07/2026), ratificada pelo Ato Técnico Conjunto RFB/CGIBS nº 1/2026 (`reguladores/rfb/outros-atos/2026/ato-152654-1-2026.md`).

## Lista de Abreviaturas e Siglas

```text
API – Application Programming Interface (Interface de Programação de Aplicações)
ATM – Administração Tributária Municipal
BC – Base de Cálculo
BM – Benefício Municipal
CBS – Contribuição Social sobre Bens e Serviços
CEP – Código de Endereçamento Postal
cClassTrib – Código de Classificação Tributária
CNPJ – Cadastro Nacional da Pessoa Jurídica
COFINS – Contribuição para o Financiamento da Seguridade Social
CPF – Cadastro de Pessoas Físicas
CST – Código de Situação Tributária
DANFSe – Documento Auxiliar da Nota Fiscal de Serviço Eletrônica
DPS – Declaração de Prestação de Serviços
ERP – Enterprise Resource Planning (Sistema de Planejamento dos Recursos da Empresa)
IBGE – Instituto Brasileiro de Geografia e Estatística
IBS – Imposto sobre Bens e Serviços
IRRF – Imposto de Renda Retido na Fonte
ISSQN – Imposto Sobre Serviços de Qualquer Natureza
NBS – Nomenclatura Brasileira de Serviços
NIF – Número de Identificação Fiscal
NFS-e – Nota Fiscal de Serviço Eletrônica Nacional
PIS – Programa de Integração Social
SN – Simples Nacional
UF – Unidade da Federação
XML – eXtensible Markup Language (Linguagem de Marcação Extensível)
```

## HISTÓRICO DE VERSÕES

```text
Versão    Data        Alterações de Versão

1.0

1.01      30/06/2026 Alteração da data de suspensão da API de geração do DANFSe.
                     Alteração da data de suspensão da API de geração do DANFSe;
1.02      14/07/2026 Quantidade de caracteres dos campos; Ajuste no tratamento dos campos
                     vPis, vCofins e tpRetPisCofins; Outras correções pontuais.
                     Atualizações no DANFSe Padrão para inclusão de campos próprios do
1.03      02/12/2026 Simples Nacional e outros ajustes pontuais; Especificação do DANFSe
                     Especial, para os Novos Fatos Geradores.
                     Correção da fórmula do Total de Ajustes (Deduções/Reduções) para o
1.03.01   15/12/2026
                     ISSQN
```

## Resumo do Documento

```text
Descrição:       Este documento trata das especificações técnicas do DANFSe.

Destinação:      Empresas e desenvolvedoras de softwares de emissão de NFS-e, ERPs e sistemas
                 fiscais.
```

## 1. Introdução

```text
       Este documento é parte integrante da Documentação Técnica da Nota Fiscal de Serviço
Eletrônica – NFS-e e tem por objetivo a especificação técnica do Documento Auxiliar da Nota Fiscal
de Serviço Eletrônica – DANFSe.
       Esta nota técnica servirá de base para a geração do DANFSe por meio de softwares de emissão
de NFS-e, ERPs e sistemas fiscais, motivo pelo qual, a API de geração do DANFSe
(https://adn.nfse.gov.br/danfse/docs/index.html) foi sobrestada (suspensa) na data de 03 de
agosto de 2026.
       Cumpre esclarecer que, em relação às operações que serão formalizadas por NFS-e e que são
enquadradas como novos fatos geradores, no campo de incidência do IBS e da CBS, mas que não
eram operações formalizadas por documento fiscal (seção “3.a)” da Nota Técnica nº 007, de 7 de
fevereiro de 2026), o DANFSe deverá observar as disposições específicas estabelecidas na
Seção 3 dessa Nota Técnica.
```

## 2. DANFSe

```text
       O DANFSe é o documento auxiliar da NFS-e impresso em papel com os objetivos de:

           a) Facilitar a consulta resumida dos dados da NFS-e, provendo a necessidade de
              representações impressas previstas na legislação; e
           b) Auxiliar os processos administrativos e financeiros do destinatário não credenciado
              como emissor de NFS-e.

       O DANFSe será impresso:

           a) Em condições normais, em qualquer tipo de papel, exceto papel jornal; e
           b) Em uma única via, salvo quando houver disposição expressa em outro sentido.

       O DANFSe emitido para representar NFS-e gerada para fins de teste em ambiente de produção
restrita (tag <tpAmb> = 2 – Homologação) sempre deverá conter a expressão “NFS-e SEM
VALIDADE JURÍDICA” no cabeçalho, abaixo do título “Documento Auxiliar da NFS-e”,
observando o descrito no item 2.4.3.
       Os “TOTAIS APROXIMADOS DE TRIBUTOS” calculados pela empresa, correspondente a
totalidade dos tributos federais, estaduais e municipais, conforme disposto na Lei nº 12.741/2012,
cuja incidência influa na formação do respectivo preço de venda, constará no campo de “Informações
Complementares”.

   2.1.        Campos do DANFSe
       Os campos do DANFSe deverão representar o conteúdo das respectivas TAG XML da NFS-e
emitida. Não poderão ser impressas informações que não constem do arquivo da NFS-e.
       Em alguns casos, o conteúdo dos campos poderá ser impresso em mais de uma linha desde
que a leitura possa ser feita de forma clara.
       O item 2.4.5 dessa Nota Técnica traz a sugestão de tamanhos a serem seguidos para cada
campo, que garantem a legibilidade prevista na legislação. Embora os tamanhos descritos no item
2.4.5 não sejam obrigatórios, o DANFSe deverá ser impresso conforme o modelo permitido (previsto
no item 2.2.4) e utilizando-se os tamanhos mínimos de fonte descritos no item 2.4 e seguintes.
       No mesmo sentido, a quantidade de caracteres para cada campo sugerida no item 2.4.5 não
tem caráter obrigatório, podendo-se utilizar quantidade diversa, acrescida de reticências (...), quando
o campo não suportar a totalidade de caracteres do texto a ser inserido.

   2.1.1       Chave de Acesso
       A chave de acesso será impressa em único bloco contendo 50 dígitos.

   2.1.2       Dados de Identificação da NFS-e
       Deverá conter a identificação da NFS-e, composta, além do cabeçalho descrito no item 2.4.3,
por no mínimo:

           •   Chave de Acesso da NFS-e;
           •   Número da NFS-e;
           •   Competência da NFS-e;
           •   Data e Hora da emissão da NFS-e;
           •   Número da DPS;
           •   Série da DPS;
           •   Data e Hora da emissão da DPS;
           •   Emitente da NFS-e;
           •   Situação da NFS-e; e
           •   Finalidade.

   2.1.3       Dados do Prestador/Fornecedor
      Deverá conter a identificação do prestador/fornecedor do serviço/operação, composta no
mínimo por:

           •   CNPJ / CPF / NIF;
           •   Indicador Municipal (Inscrição);
           •   Telefone;
           •   Nome / Nome empresarial;
           •   Município / Sigla UF;
           •   Código IBGE / CEP
           •   Endereço (logradouro, número, complemento e bairro)*;
           •   Email*;
           •   Informação sobre o Simples Nacional da Data de Competência;
           •   Regime de Apuração Tributária pelo Simples Nacional; e
           •   Regime de Apuração pelo Simples Nacional para IBS/CBS.

      * Ver nota 1 do item 2.4.5.

   2.1.4       Dados do Tomador/Adquirente
      Deverá conter a identificação do tomador/adquirente do serviço/operação, composta no
mínimo por:

           •   CNPJ / CPF / NIF;
           •   Indicador Municipal (Inscrição);
           •   Telefone;
           •   Nome / Nome empresarial;
           •   Município / Sigla UF;
           •   Código IBGE / CEP
           •   Endereço (logradouro, número, complemento e bairro)*; e
           •   Email*;

      * Ver nota 1 do item 2.4.5.

   2.1.5       Dados do Destinatário da Operação
      Deverá conter a identificação do destinatário da operação, composta no mínimo por:

        •   CNPJ / CPF / NIF;
        •   Telefone;
        •   Nome / Nome empresarial;
        •   Município / Sigla UF;
        •   Código IBGE / CEP
        •   Endereço (logradouro, número, complemento e bairro)*; e
        •   Email*;

   * Ver nota 1 do item 2.4.5.

2.1.6       Dados do Intermediário da Operação
   Deverá conter a identificação do intermediário da operação, composta no mínimo por:

        •   CNPJ / CPF / NIF;
        •   Indicador Municipal (Inscrição);
        •   Telefone;
        •   Nome / Nome empresarial;
        •   Município / Sigla UF;
        •   Código IBGE / CEP
        •   Endereço (logradouro, número, complemento e bairro)*; e
        •   Email*;

   * Ver nota 1 do item 2.4.5.

2.1.7       Dados do Serviço Prestado
   Deverá conter a identificação do serviço prestado, composta no mínimo por:

        •   Código de Tributação Nacional / Municipal;
        •   Código da NBS;
        •   Local da Prestação / Sigla UF / País;
        •   Descrição do Código de Tributação Nacional / Municipal;
        •   Descrição do Serviço; e
        •   Descrição do Código da Atividade do Simples Nacional*.

   * Ver nota 6 do item 2.4.5.

2.1.8        Dados da Tributação Municipal (ISSQN)
   Deverá conter os dados da tributação municipal*, compostos no mínimo por:

         •   Tipo de Tributação do ISSQN;
         •   Município / Sigla UF / País de Incidência do ISSQN;
         •   Regime Especial de Tributação do ISSQN**;
         •   Tipo de Imunidade do ISSQN**;
         •   Suspensão da Exigibilidade do ISSQN**;
         •   Número Processo Suspensão**;
         •   Benefício Municipal**;
         •   Cálculo do BM**;
         •   Total de Ajustes (Deduções/Reduções)**;
         •   Desconto Incondicionado**;
         •   BC ISSQN;
         •   Alíquota Aplicada;
         •   Retenção do ISSQN; e
         •   ISSQN Apurado;

   * Ver nota 4 do item 2.4.5.
   ** Ver nota 6 do item 2.4.5.

2.1.9        Dados da Tributação Federal (Exceto CBS)
   Deverá conter os dados da tributação federal, compostos no mínimo por:

         •   IRRF;
         •   Contribuição Previdenciária – Retida;
         •   Contribuições Sociais – Retidas;
         •   PIS – Débito Apuração Própria*;
         •   COFINS – Débito Apuração Própria*; e
         •   Descrição das Contribuições Sociais – Retidas*;

   * Ver nota 7 do item 2.4.5.

2.1.10       Dados da Tributação IBS/CBS
   Deverá conter os dados da tributação do IBS/CBS, compostos por:

         •   Código da Situação Tributária – CST / Classificação da Situação Tributária –
             cClassTrib;
         •   Indicador de Operação / Código IBGE do município de Incidência / Município de
             Incidência / Sigla UF;
         •   Ajustes da Base de Cálculo;
         •   Base de Cálculo Após Ajustes;
         •   Reduções da Alíquota do IBS / Reduções da Alíquota da CBS;
         •   Alíquota do IBS Estadual / IBS Municipal;
         •   Alíquota Efetiva do IBS Municipal;
         •   Valor Apurado do IBS Municipal;
         •   Alíquota Efetiva do IBS Estadual;
         •   Valor Apurado do IBS Estadual;
         •   Valor Total Apurado do IBS;
         •   Alíquota da CBS;
         •   Alíquota Efetiva da CBS; e
         •   Valor Total Apurado da CBS;

2.1.11       Dados do Simples Nacional
   Deverá conter os dados do Simples Nacional*, compostos por:

         •   Receita Bruta no Simples Nacional*;
         •   Alíquota Total do IBS no Simples Nacional**;
         •   Valor Apurado do IBS no Simples Nacional**;
         •   Alíquota da CBS no Simples Nacional**;
         •   Valor Apurado da CBS no Simples Nacional**;

   * Ver nota 5 do item 2.4.5.
   ** Ver nota 6 do item 2.4.5.

2.1.12       Dados do Valor Total da NFS-E
   Deverá conter os dados do valor total da NFS-e, compostos por:

         •   Valor da Operação / Serviço;
         •   Desconto Incondicionado;

            •   Desconto Condicionado;
            •   Total das Retenções (ISSQN / Federais);
            •   Valor Líquido da NFS-e;
            •   Total do IBS/CBS; e
            •   Valor Líquido da NFS-e + IBS/CBS;

   2.1.13       Dados de Informações Complementares
       Deverá conter os dados de informações complementares da NFS-e, compostos, quando
preenchidos, entre outros, por:

            •   Dados do bloco Imóvel;
            •   Dados do bloco Obra;
            •   Dados do bloco Evento;
            •   Dados do bloco Informações Complementares;
            •   Informações Complementares de uso da Administração Municipal; e
            •   Totais Aproximados dos Tributos;

       Obs.: Todos os campos de informações complementares, se preenchidos, devem ser exibidos
por completo, salvo o campo "xInfCom", que deve ser abreviado priorizando os demais.

       * Ver Nota 12 do item 2.4.5.

   2.1.14       Canhoto (Opcional)
       Deverá conter os seguintes campos:

            •   Data de cientificação;
            •   Identificação e Assinatura;
            •   Nº da NFS-e / Chave da NFS-e;

   2.2.         Formulário
       Para a impressão do DANFSe poderá ser utilizado qualquer tipo de papel, com exceção de
papel jornal, desde que seja garantido o contraste necessário para assegurar leitura do código de barras
bidimensional (QR Code) sem problemas.
       O DANFSe deverá ser impresso, obrigatoriamente, em uma única página.

   2.2.1        Tamanho do Papel
       A impressão do DANFSe deverá ser efetuada em modo retrato, utilizando-se formulários de
tamanho mínimo A4 (210 x 297mm).

   2.2.2        Margem Lateral no Formulário
       As margens entre o corpo impresso do DANFSe e o final do formulário deverão ter, no
mínimo, 0,15cm e no máximo 0,20cm em cada lateral (inclusive nas margens superior e inferior).

   2.2.3        Espessura das Linhas e Sombreamento
       As linhas divisórias dos blocos de conteúdo do DANFSe deverão ter 0,5 (meio) ponto de
espessura. Além disso, página deverá ter borda de 1 (um) ponto de espessura.
       O cabeçalho, os títulos de cada bloco de campos e os campos “Emitente da NFS-e” e “Valor
Líquido da NFS-e + IBS/CBS” devem ter sombreamento (fundo) na cor cinza claro (5% de
densidade), para contraste, mantendo-se o fundo branco (0% de densidade) para os demais
campos/dados.

   2.2.4        Modelo de DANFSe Permitido
       Deverá ser utilizado o modelo de DANFSe conforme Anexo I, devendo a disposição de
campos obrigatoriamente obedecer ao disposto no respectivo anexo.

   2.3.         Supressões e Modificações Permitidas
       Poderão ser feitas as seguintes supressões/alterações no DANFSe:

   2.3.1     Bloco “Tomador/Adquirente da Operação”, “Destinatário da Operação”,
       “Intermediário da Operação” e “Tributação Municipal (ISSQN)”
       Caso não sejam preenchidos ou não se apliquem à operação, pode-se suprimir os campos dos
blocos “Tomador/Adquirente da Operação”, “Destinatário da Operação”, “Intermediário da
Operação” e/ou “Tributação Municipal (ISSQN)” e efetuar os seguintes ajustes:

           •    Informar, nos respectivos blocos, apenas: "TOMADOR/ADQUIRENTE DA
                OPERAÇÃO NÃO IDENTIFICADO NA NFS-e", "DESTINATÁRIO DA
                OPERAÇÃO NÃO IDENTIFICADO NA NFS-e", "INTERMEDIÁRIO DA
                OPERAÇÃO NÃO IDENTIFICADO NA NFS-e" e/ou                        “TRIBUTAÇÃO

               MUNICIPAL (ISSQN) - OPERAÇÃO NÃO SUJEITA AO ISSQN”, respectivamente,
               observado o tamanho mínimo do bloco, conforme item 2.4.5, notas 2 e 4;
           •   Aumentar a altura do quadro “Descrição do Serviço” e/ou “Informações
               Complementares” no mesmo valor da redução obtida com a redução dos campos dos
               referidos blocos.

   2.3.2    Bloco “Destinatário da Operação” quando o destinatário for o próprio
       Tomador/Adquirente
       Caso o destinatário da operação seja o próprio tomador/adquirente (tag <indDest> = 0 – O
destinatário é o próprio tomador/adquirente identificado na NFS-e) , pode-se suprimir os campos do
bloco “Destinatário da Operação” e efetuar os seguintes ajustes:

           •   Informar, no respectivo bloco, apenas: “O DESTINATÁRIO É O PRÓPRIO
               TOMADOR/ADQUIRENTE DA OPERAÇÃO”, observado o tamanho mínimo do
               bloco, conforme item 2.4.5, nota 3;
           •   Aumentar a altura do bloco “Descrição do Serviço” e/ou “Informações
               Complementares” no mesmo valor da redução obtida com a redução dos campos do
               referido bloco.

   2.3.3     Bloco “Simples Nacional” quando o Prestador/Fornecedor for Não Optante pelo
       regime do Simples Nacional.
       Caso o Prestador/Fornecedor seja não optante pelo regime do Simples Nacional (tag
<opSimpNac> = 1 - Não Optante), pode-se suprimir os campos do bloco “Simples Nacional” e efetuar
os seguintes ajustes:

           •   Aumentar a altura do bloco “Descrição do Serviço” e/ou “Informações
               Complementares” no mesmo valor da redução obtida com a redução dos campos do
               referido bloco.

   2.3.4       Bloco de Canhoto
       Caso o emitente opte por não utilizar o bloco de “Canhoto”, poderá aumentar o bloco
“Descrição do Serviço” e/ou “Informações Complementares” suprimindo os campos do referido
bloco e deslocando para baixo os campos seguintes. Os ajustes deverão ser feitos no mesmo valor da
supressão realizada.

   2.4.       Padrões de Caracteres (Tipos de Fontes)
       Todos os caracteres deverão estar impressos nas fontes Arial para os títulos/labels e Microsoft
Sans Serif para os conteúdos, em preto sólido (K100) e espaçamento normal.

   2.4.1      Títulos (labels) dos Blocos de Campos
       Deverá ter tamanho de sete (7) pontos, impresso em negrito e caixa alta (maiúsculo),
observada a regra do item 2.4.

   2.4.2      Títulos (labels) dos Campos
       Deverá ter tamanho de seis (6) pontos, impresso em negrito, com a primeira letra de cada
palavra maiúscula e o restante minúsculo, conforme disposto no item 2.4.
       Os títulos (labels) dos campos dispostos no item 2.1.2 (Dados de Identificação da NFS-e)
deverão ter tamanho de sete (7) pontos, impressos em negrito, todos em caixa alta (maiúsculo), nos
termos do item 2.4.

   2.4.3      Conteúdo do Bloco de Campos de Identificação do Documento
       O conteúdo dos campos de identificação do DANFSe deverá observar:

              •   o cabeçalho deverá conter:
                      o no       canto   esquerdo,   a   logomarca   da    NFS-e,   disponível    em:
                          https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/logos-da-
                          nfs-e/Logo%20-%20NFS-e%20-%20Horizontal.png/view;
                      o ao centro, a descrição “DANFSe v2.1” e, logo abaixo, a identificação
                          “Documento Auxiliar da NFS-e”, impressas em negrito, com tamanho de
                          nove (9) pontos e fonte Arial;
                      o no canto direito, a identificação (nome) do município do emitente, impressa
                          em formato normal, com tamanho de 8 (oito) pontos; o ambiente gerador
                          da NFS-e; e o tipo de ambiente do Sistema Nacional NFS-e, impressos em
                          formato normal, com tamanho de 6 (seis) pontos; todos com fonte
                          Microsoft Sans Serif.
              •   o conteúdo dos campos deverá ter tamanho de sete (7) pontos, impresso em
                  formato normal, observada a regra do item 2.4;

          •   à direita dos campos de identificação, dispor código de barras bidimensional (QR
              Code), para consulta rápida via dispositivos móveis, indicando o endereço:
              “https://www.nfse.gov.br/ConsultaPublica/?tpc=1&chave=”, adicionando, após o
              sinal de igual (=), a Chave de Acesso da respectiva NFS-e;
          •   o QR Code deverá ter dimensões mínimas de 1,52 cm x 1,52 cm; e coordenadas
              (X/Y): X: 17,48 cm e Y: 1,67 cm;
          •   abaixo do QR Code, a descrição complementar: “A autenticidade desta NFS-e
              pode ser verificada pela leitura deste código QR ou pela consulta da chave de
              acesso no portal nacional da NFS-e”, disposta em 3 (três) linhas, com tamanho de
              seis (6) pontos, impressa em formato normal e fonte Microsoft Sans Serif.

   Observação: no cabeçalho, apenas no caso de NFS-e gerada para fins de teste em
   ambiente de produção restrita (tag <tpAmb> = 2 – Homologação) deve ser incluída a
   expressão “NFS-e SEM VALIDADE JURÍDICA”, impressa em negrito, com tamanho de
   nove (9) pontos, fonte Arial e em vermelho sólido (M100/Y100), abaixo do título “Documento
   Auxiliar da NFS-e”, conforme modelo abaixo:

2.4.4     Conteúdo dos Campos dos Demais Blocos
   O conteúdo dos campos dos demais blocos do DANFSe deverá observar:

          •   os títulos (labels) dos campos deverão observar a regra do item 2.4.2;
          •   o conteúdo dos campos deverá ter tamanho de sete (7) pontos, impresso em
              formato normal, conforme disposto no item 2.4.

   2.4.5 Tamanho dos Campos
           Esta seção apresenta a sugestão de tamanho e posição de cada campo. Todas as medidas estão em
centímetros:
                  NOME                                                              Posição c/
                                                                    Tamanhos                                                              Tam. do
                                                                                     relação à      Outros Campos / Observações
                                     Caminho no XML      Campo       Mínimos                                                              Campo
 BLOCO                                                                               margem
   CAMPO                                                            Alt.   Larg.    Esq.    Sup.
 CABEÇALHO                                                          1,16    20,40    0,30    0,30
   LOGOMARCA DA NFS-e                                               0,85     4,00    0,49    0,44
   QUADRO DA DESCRIÇÃO "DANFSe..."                                  1,16    10,19    5,41    0,30     Centralizar o texto no quadro.
   QUADRO DA IDENT.
                                                                    1,16    5,09    15,62    0,30
   MUNICÍPIO/AMBIENTE
                                                                                                     Concatenar os dois campos. Ex.
                                                                                                         Município / UF. Informar
                                     NFSe/infNFSe/ +
                                                         xLocEmi                                         "Município: CCCC / CC".
   MUNICÍPIO                         NFSe/infNFSe/emi               0,64    5,09    15,62    0,30                                            37
                                                          + UF                                        Obs.: Não exibir, quando o
                                     t/enderNac/
                                                                                                      item do cód. de tributação
                                                                                                      nacional informado for 99.
   AMBIENTE GERADOR                  NFSe/infNFSe/       ambGer     0,24    5,09    15,62    0,97                                            1
                                     NFSe/infNFSe/DPS
   TIPO DE AMBIENTE                                       tpAmb     0,24    5,09    15,62    1,22                                            1
                                     /infDPS/
 DADOS DA NFS-e                                                     2,84   20,40     0,30    1,48
                                                                                                      Informar o id da NFS-e sem o
   CHAVE DE ACESSO DA NFS-E          NFSe/infNFSe/          id      0,77   15,30     0,30    1,48                                            50
                                                                                                             prefixo "NFS".
   NÚMERO DA NFS-e                   NFSe/infNFSe/        nNFSe     0,67    5,09     0,30    2,27                                            13
                                     NFSe/infNFSe/DPS
   COMPETÊNCIA DA NFS-e                                  dCompet    0,67    5,09     5,41    2,27             DD/MM/AAAA                     10
                                     /infDPS/
   DATA E HORA DA EMISSÃO DA NFS-E   NFSe/infNFSe/       dhProc     0,67    5,09    10,51    2,27       DD/MM/AAAA hh:mm:ss                  19
                                     NFSe/infNFSe/DPS
   NÚMERO DA DPS                                          nDPS      0,67    5,09     0,30    2,27                                            15
                                     /infDPS/
                                     NFSe/infNFSe/DPS
   SÉRIE DA DPS                                           serie     0,67    5,09     5,41    2,96                                            5
                                     /infDPS/
                                     NFSe/infNFSe/DPS
   DATA E HORA DA EMISSÃO DA DPS                          dhEmi     0,67    5,09    10,51    2,96       DD/MM/AAAA hh:mm:ss                  19
                                     /infDPS/
                                                                                                     Leiaute prevê 3 opções, que são
                                     NFSe/infNFSe/DPS                                                 indicadas pelos números 1 a 3.
   EMITENTE DA NFS-E                                      tpEmit    0,67    5,09     0,30    3,65                                            13
                                     /infDPS/                                                       Utilizar a descrição destas opções.
                                                                                                                Ex.: Prestador.
                                                                                                       Utilizar a descrição das opções
                                                                                                      previstas no leiaute. Preencher
                                                                                                        com reticências (...), caso a
   SITUAÇÃO DA NFS-E                 NFSe/infNFSe/        cStat     0,67    5,09     5,41    3,65                                            40
                                                                                                     descrição supere 37 caracteres.
                                                                                                    Ex.: NFS-e de Decisão Judicial ou
                                                                                                                  Administ...
                                                                                                       Utilizar a descrição das opções
                                                                                                      previstas no leiaute. Preencher
                                     NFSe/infNFSe/DPS
   FINALIDADE                                            finNFSe    0,67    5,09    10,51    3,65       com reticências (...), caso a        40
                                     /infDPS/
                                                                                                     descrição supere 37 caracteres.
                                                                                                              Ex.: NFS-e regular.
   QUADRO DO QR CODE                                                1,52    1,52    17,48    1,67
   QUADRO COMPLEMENTO QR CODE                                       0,68    4,72    15,80    3,36
 PRESTADOR / FORNECEDOR                                             0,63    5,09     0,30    4,34
                                                          CNPJ /
                                     NFSe/infNFSe/DPS                                                     nn.nnn.nnn/nnnn-nn /            18 / 14 /
   CNPJ / CPF / NIF                                       CPF /     0,63    5,09     5,41    4,34
                                     /infDPS/prest/                                                       nnn.nnn.nnn-nn / nnn               40
                                                           NIF
                                     NFSe/infNFSe/DPS
   INDICADOR MUNICIPAL (INSCRIÇÃO)                         IM       0,63    5,09    10,51    4,34                                            15
                                     /infDPS/prest/
                                     NFSe/infNFSe/DPS
   TELEFONE                                                fone     0,63    5,09    15,62    4,34                                            20
                                     /infDPS/prest/
                                                                                                     Preencher com reticências (...),
                                     NFSe/infNFSe/DPS
   NOME / NOME EMPRESARIAL                               xNome      0,63   10,19     0,30    4,99      caso a descrição supere 77            80
                                     /infDPS/prest/
                                                                                                               caracteres.
                                                                                                      Leiaute prevê a informação do
                                     NFSe/infNFSe/DPS
                                                                                                    código do município com 7 dígitos
                                     /infDPS/prest/end
                                                                                                       da Tabela do IBGE. Utilizar a
                                     /endNac/ ou         cMun ou
   MUNICÍPIO / SIGLA UF                                             0,63    5,09    10,51    4,99       descrição destes códigos.            37
                                     NFSe/infNFSe/DPS    xCidade
                                                                                                     Concatenar o nome do município
                                     /infDPS/prest/end
                                                                                                        com a respectiva UF. Ex.:
                                     /endExt/
                                                                                                              Município / UF.
                                     NFSe/infNFSe/DPS
                                     /infDPS/prest/end
                                                          cMun +                                         Concatenar os campos.
                                     /endNac/ ou
   CÓDIGO IBGE / CEP                                      CEP ou    0,63    5,09    15,62    4,99    Ex.: nnnnnnn / nn.nnn-nnn ou            21
                                     NFSe/infNFSe/DPS
                                                         cEndPost                                    nnnnnnn / nnnnnnnnnnn (ext)
                                     /infDPS/prest/end
                                     /endExt/
                                                                                                    Concatenar todos os campos do
                                                          xLgr,
                                     NFSe/infNFSe/DPS                                               endereço. Ex.: ccc, ccc, ccc, ccc.
                                                          nro,
   ENDEREÇO                          /infDPS/prest/end              0,63   10,19     0,30    5,62   Preencher com reticências (...),         80
                                                          xCpl,
                                     /                                                                caso a descrição supere 77
                                                         xBairro
                                                                                                          caracteres. Nota 1
                                     NFSe/infNFSe/DPS
   EMAIL                                                  email     0,63   10,19    10,51    5,62                Nota 1                      80
                                     /infDPS/prest/

                                                                                                      Leiaute prevê 3 opções, que são
                                                                                                       indicadas pelos números 1 a 3.
                                       NFSe/infNFSe/DPS
  SIMPLES NACIONAL NA DATA DE                              opSimpN                                   Utilizar a descrição destas opções.
                                       /infDPS/prest/reg              0,63    5,09    0,30    6,28                                            40
  COMPETÊNCIA                                                 ac                                      Preencher com reticências (...),
                                       Trib/
                                                                                                          caso a descrição supere 37
                                                                                                        caracteres. Ex.: Não Optante.
                                                                                                      Leiaute prevê 3 opções, que são
                                                                                                       indicadas pelos números 1 a 3.
                                                                                                     Utilizar a descrição destas opções.
                                       NFSe/infNFSe/DPS
  REGIME DE APURAÇÃO TRIBUTÁRIA                            regApTri                                   Preencher com reticências (...),
                                       /infDPS/prest/reg              0,63   10,19   10,51    6,28                                            80
  PELO SN                                                    bSN                                          caso a descrição supere 77
                                       Trib/
                                                                                                          caracteres. Ex.: Regime de
                                                                                                      apuração dos tributos federais e
                                                                                                      municipal pelo Simples Nacional.
                                                                                                      Leiaute prevê 3 opções, que são
                                                                                                       indicadas pelos números 1 a 3.
                                       NFSe/infNFSe/DPS                                              Utilizar a descrição destas opções.
  REG. APUR. TRIBUTÁRIA PELO SN PARA                       regApIB
                                       /infDPS/prest/reg              0,63    5,09   15,62    6,28    Preencher com reticências (...),        40
  IBS/CBS                                                  SCBSSN
                                       Trib/                                                              caso a descrição supere 37
                                                                                                          caracteres. Ex.: IBS e CBS
                                                                                                              apurados pelo SN.
TOMADOR / ADQUIRENTE                                                  0,63    5,09    0,30    6,93                  Nota 2
                                                            CNPJ /
                                       NFSe/infNFSe/DPS                                                    nn.nnn.nnn/nnnn-nn /            18 / 14 /
  CNPJ / CPF / NIF                                          CPF /     0,63    5,09    5,41    6,93
                                       /infDPS/toma/                                                       nnn.nnn.nnn-nn / nnn               40
                                                             NIF
                                       NFSe/infNFSe/DPS
  INDICADOR MUNICIPAL (INSCRIÇÃO)                            IM       0,63    5,09   10,51    6,93                                            15
                                       /infDPS/toma/
                                       NFSe/infNFSe/DPS
  TELEFONE                                                   fone     0,63    5,09   15,62    6,93                                            20
                                       /infDPS/toma/
                                                                                                      Preencher com reticências (...),
                                       NFSe/infNFSe/DPS
  NOME / NOME EMPRESARIAL                                  xNome      0,63   10,19    0,30    7,57       caso a descrição supere 77           80
                                       /infDPS/toma/
                                                                                                                 caracteres.
                                                                                                       Leiaute prevê a informação do
                                       NFSe/infNFSe/DPS
                                                                                                     código do município com 7 dígitos
                                       /infDPS/toma/end
                                                                                                        da Tabela do IBGE. Utilizar a
                                       /endNac/ ou         cMun ou
  MUNICÍPIO / SIGLA UF                                                0,63    5,09   10,51    7,57        descrição destes códigos.           37
                                       NFSe/infNFSe/DPS    xCidade
                                                                                                      Concatenar o nome do município
                                       /infDPS/toma/end
                                                                                                          com a respectiva UF. Ex.:
                                       /endExt/
                                                                                                               Município / UF.
                                       NFSe/infNFSe/DPS
                                       /infDPS/toma/end
                                                            cMun +                                        Concatenar os campos.
                                       /endNac/ ou
  CÓDIGO IBGE / CEP                                         CEP ou    0,63    5,09   15,62    7,57    Ex.: nnnnnnn / nn.nnn-nnn ou            21
                                       NFSe/infNFSe/DPS
                                                           cEndPost                                   nnnnnnn / nnnnnnnnnnn (ext)
                                       /infDPS/toma/end
                                       /endExt/
                                                                                                     Concatenar todos os campos do
                                                            xLgr,
                                       NFSe/infNFSe/DPS                                              endereço. Ex.: ccc, ccc, ccc, ccc.
                                                            nro,
  ENDEREÇO                             /infDPS/toma/end               0,63   10,19    0,30    8,22   Preencher com reticências (...),         80
                                                            xCpl,
                                       /                                                               caso a descrição supere 77
                                                           xBairro
                                                                                                           caracteres. Nota 1
                                       NFSe/infNFSe/DPS
  E-MAIL                                                    email     0,63   10,19   10,51    8,22                Nota 1                      80
                                       /infDPS/toma/
DESTINATÁRIO DA OPERAÇÃO                                              0,63    5,09    0,30    8,87           Nota 2 e Nota 3
                                                            CNPJ /
                                       NFSe/infNFSe/DPS                                                    nn.nnn.nnn/nnnn-nn /            18 / 14 /
  CNPJ / CPF / NIF                                          CPF /     0,63    5,09    5,41    8,87
                                       /infDPS/dest/                                                       nnn.nnn.nnn-nn / nnn               40
                                                             NIF
                                       NFSe/infNFSe/DPS
  TELEFONE                                                   fone     0,63    5,09   15,62    8,87                                            20
                                       /infDPS/dest/
                                                                                                      Preencher com reticências (...),
                                       NFSe/infNFSe/DPS
  NOME / NOME EMPRESARIAL                                  xNome      0,63   10,19    0,30    9,52       caso a descrição supere 77           80
                                       /infDPS/dest/
                                                                                                                 caracteres.
                                                                                                       Leiaute prevê a informação do
                                       NFSe/infNFSe/DPS
                                                                                                     código do município com 7 dígitos
                                       /infDPS/dest/end/
                                                                                                        da Tabela do IBGE. Utilizar a
                                       endNac/ ou          cMun ou
  MUNICÍPIO / SIGLA UF                                                0,63    5,09   10,51    9,52        descrição destes códigos.           37
                                       NFSe/infNFSe/DPS    xCidade
                                                                                                      Concatenar o nome do município
                                       /infDPS/dest/end/
                                                                                                          com a respectiva UF. Ex.:
                                       endExt/
                                                                                                               Município / UF.
                                       NFSe/infNFSe/DPS
                                       /infDPS/dest/end/
                                                            cMun +                                        Concatenar os campos.
                                       endNac/ ou
  CÓDIGO IBGE / CEP                                         CEP ou    0,63    5,09   15,62    9,52    Ex.: nnnnnnn / nn.nnn-nnn ou            21
                                       NFSe/infNFSe/DPS
                                                           cEndPost                                   nnnnnnn / nnnnnnnnnnn (ext)
                                       /infDPS/dest/end/
                                       endExt/
                                                                                                     Concatenar todos os campos do
                                                            xLgr,
                                                                                                     endereço. Ex.: ccc, ccc, ccc, ccc.
                                       NFSe/infNFSe/DPS     nro,
  ENDEREÇO                                                            0,63   10,19    0,30   10,16   Preencher com reticências (...),         80
                                       /infDPS/dest/end/    xCpl,
                                                                                                       caso a descrição supere 77
                                                           xBairro
                                                                                                           caracteres. Nota 1
                                       NFSe/infNFSe/DPS
  E-MAIL                                                    email     0,63   10,19   10,51   10,16                Nota 1                      80
                                       /infDPS/dest/
INTERMEDIÁRIO DA OPERAÇÃO                                             0,63    5,09    0,30   10,82                Nota 2
                                                            CNPJ /
                                       NFSe/infNFSe/DPS                                                    nn.nnn.nnn/nnnn-nn /            18 / 14 /
  CNPJ / CPF / NIF                                          CPF /     0,63    5,09    5,41   10,82
                                       /infDPS/interm/                                                     nnn.nnn.nnn-nn / nnn               40
                                                             NIF
                                       NFSe/infNFSe/DPS
  INDICADOR MUNICIPAL (INSCRIÇÃO)                            IM       0,63    5,09   10,51   10,82                                            15
                                       /infDPS/interm/
                                       NFSe/infNFSe/DPS
  TELEFONE                                                   fone     0,63    5,09   15,62   10,82                                            20
                                       /infDPS/interm/

                                                                                                       Preencher com reticências (...),
                                     NFSe/infNFSe/DPS
  NOME / NOME EMPRESARIAL                                   xNome      0,63   10,19    0,30   11,46       caso a descrição supere 77           80
                                     /infDPS/interm/
                                                                                                                  caracteres.
                                                                                                        Leiaute prevê a informação do
                                     NFSe/infNFSe/DPS
                                                                                                      código do município com 7 dígitos
                                     /infDPS/interm/en
                                                                                                         da Tabela do IBGE. Utilizar a
                                     d/endNac/ ou          cMun ou
  MUNICÍPIO / SIGLA UF                                                 0,63    5,09   10,51   11,46        descrição destes códigos.           37
                                     NFSe/infNFSe/DPS      xCidade
                                                                                                       Concatenar o nome do município
                                     /infDPS/interm/en
                                                                                                           com a respectiva UF. Ex.:
                                     d/endExt/
                                                                                                                Município / UF.
                                     NFSe/infNFSe/DPS
                                     /infDPS/interm/en
                                                            cMun +                                          Concatenar os campos.
                                     d/endNac/ ou
  CÓDIGO IBGE / CEP                                         CEP ou     0,63    5,09   15,62   11,46     Ex.: nnnnnnn / nn.nnn-nnn ou           21
                                     NFSe/infNFSe/DPS
                                                           cEndPost                                     nnnnnnn / nnnnnnnnnnn (ext)
                                     /infDPS/interm/en
                                     d/endExt/
                                                                                                       Concatenar todos os campos do
                                                             xLgr,
                                     NFSe/infNFSe/DPS                                                  endereço. Ex.: ccc, ccc, ccc, ccc.
                                                             nro,
  ENDEREÇO                           /infDPS/interm/en                 0,63   10,19    0,30   12,11    Preencher com reticências (...),        80
                                                             xCpl,
                                     d/                                                                  caso a descrição supere 77
                                                            xBairro
                                                                                                             caracteres. Nota 1
                                     NFSe/infNFSe/DPS
  E-MAIL                                                    email      0,63   10,19   10,51   12,11                 Nota 1                     80
                                     /infDPS/interm/
SERVIÇO PRESTADO                                                       0,63    5,09    0,30   12,75
                                     NFSe/infNFSe/DPS
                                                           cTribNac
  CÓDIGO DE TRIBUTAÇÃO NACIONAL /    /infDPS/serv/cSer
                                                               +       0,63    5,09    5,41   12,75             nn.nn.nn / nnn                 14
  MUNICIPAL                          v/ +
                                                           cTribMun
                                     NFSe/infNFSe/
                                     NFSe/infNFSe/DPS
  CÓDIGO DA NBS                      /infDPS/serv/cSer      cNBS       0,63    5,09   10,51   12,75              n.nnnn.nn.nn                  9
                                     v/
                                                                                                       Concatenar o nome do município,
                                                                                                      a respectiva UF da Tabela do IBGE
                                     NFSe/infNFSe/ +       xLocPres
                                                                                                       e o nome do País. Ex.: Município /
  LOCAL DA PRESTAÇÃO / SIGLA UF /    NFSe/infNFSe/DPS       tacao +
                                                                       0,63    5,09   15,62   12,75      UF / País. Com relação ao país,       42
  PAÍS                               /infDPS/serv/locPr    cPaisPres
                                                                                                          utilizar o código de 2 dígitos,
                                     est/                    tacao
                                                                                                       conforme a Tabela de Países ISO.
                                                                                                                      Ex.: BR
                                                                                                           SE xTribMun <> “” ENTAO
                                                                                                           Descrição Municipal SENAO
                                     NFSe/infNFSe/DPS
                                                           xTribNac                                        Descrição Nacional. Utilizar
  DESCRIÇÃO DO CÓDIGO DE             /infDPS/serv/cSer
                                                               +       0,38   20,40    0,30   13,40    reticências (...), caso a descrição    170
  TRIBUTAÇÃO NACIONAL / MUNICIPAL    v/ +
                                                           xTribMun                                           supere 167 caracteres.
                                     NFSe/infNFSe/
                                                                                                          Obs.: Não há título (label)
                                                                                                           deste campo no DANFSe
                                                                                                        Leiaute prevê 9 opções, que são
                                                                                                      indicadas pelos números 07 a 14 e
                                     NFSe/infNFSe/DPS                                                    99. Utilizar a descrição destas
  CÓDIGO DA ATIVIDADE DO SIMPLES
                                     /infDPS/serv/cSer      cAtvSN     0,63   20,40    0,30   13,80     opções. Utilizar reticências (...),   170
  NACIONAL
                                     v/                                                                   caso a descrição supere 167
                                                                                                                    caracteres.
                                                                                                                      Nota 6
                                     NFSe/infNFSe/DPS
                                                           xDescSer                                    Utilizar reticências (...), caso a
  DESCRIÇÃO DO SERVIÇO               /infDPS/serv/cSer                 0,63   20,40    0,30   14,46                                           1300
                                                              v                                       descrição supere 1297 caracteres.
                                     v/
TRIBUTAÇÃO MUNICIPAL (ISSQN)                                           0,63    5,09    0,30   15,10                    Nota 4
                                                                                                        Leiaute prevê 4 opções, que são
                                     NFSe/infNFSe/DPS
                                                           tribISSQ                                      indicadas pelos números 1 a 4.
  TIPO DE TRIBUTAÇÃO DO ISSQN        /infDPS/valores/tri               0,63    5,09    0,30   15,10                                            21
                                                               N                                       Utilizar a descrição destas opções.
                                     b/tribMun/
                                                                                                            Ex.: Operação Tributável.
                                                                                                       Concatenar o nome do município,
                                                                                                      a respectiva UF da Tabela do IBGE
                                     NFSe/infNFSe/ +       xLocInci
                                                                                                       e o nome do País. Ex.: Município /
  MUNICÍPIO / SIGLA UF / PAÍS DA     NFSe/infNFSe/DPS        d+
                                                                       0,63   10,19    5,41   15,10      UF / País. Com relação ao país,       42
  INCIDÊNCIA DO ISSQN                /infDPS/valores/tri   cPaisRes
                                                                                                          utilizar o código de 2 dígitos,
                                     b/tribMun/               ult
                                                                                                       conforme a Tabela de Países ISO.
                                                                                                                       Ex.: BR
                                                                                                        Leiaute prevê 8 opções, que são
                                     NFSe/infNFSe/DPS                                                 indicadas pelos números 0 a 6 e 9.
  REGIME ESPECIAL DE TRIBUTAÇÃO DO                         regEspTri
                                     /infDPS/prest/reg                 0,63    5,09    0,30   15,10    Utilizar a descrição destas opções.     27
  ISSQN                                                        b
                                     Trib/                                                                        Ex.: Estimativa.
                                                                                                                       Nota 6
                                                                                                        Leiaute prevê 5 opções, que são
                                                                                                         indicadas pelos números 1 a 5.
                                                                                                       Utilizar a descrição destas opções.
                                     NFSe/infNFSe/DPS
                                                           tpImunid                                      Utilizar reticências (...), caso a
  TIPO DE IMUNIDADE DO ISSQN         /infDPS/valores/tri               0,63    5,09    5,41   15,74                                            40
                                                              ade                                       descrição supere 37 caracteres.
                                     b/tribMun/
                                                                                                       Ex.: Livros, jornais, periódicos e o
                                                                                                                       papel...
                                                                                                                       Nota 6
                                                                                                       Se for o caso, utilizar as seguintes
                                                                                                      descrições: Exigibilidade Suspensa
                                     NFSe/infNFSe/DPS                                                  por Decisão Judicial; Exigibilidade
  SUSPENSÃO DA EXIGIBILIDADE DO      /infDPS/valores/tri                                                      Suspensa por Processo
                                                            tpSusp     0,63    5,09   10,51   15,74                                            40
  ISSQN                              b/tribMun/exigSus                                                   Administrativo. Preencher com
                                     p/                                                                reticências (...), caso a descrição
                                                                                                               supere 37 caracteres.
                                                                                                                       Nota 6
                                     NFSe/infNFSe/DPS      nProcess
  NÚMERO PROCESSO SUSPENSÃO                                            0,63    5,09   15,62   15,74                 Nota 6                     30
                                     /infDPS/valores/tri      o

                                     b/tribMun/exigSus
                                     p/
                                                                                                       Leiaute prevê 4 opções, que são
                                                                                                        indicadas pelos números 1 a 4.
                                     NFSe/infNFSe/valo
  BENEFÍCIO MUNICIPAL                                        tpBM      0,63    5,09    0,30   16,40   Utilizar a descrição destas opções.    40
                                     res/
                                                                                                                  Ex.: Isenção.
                                                                                                                     Nota 6
                                     NFSe/infNFSe/valo
                                                           vCalcBM
                                     res/ ou
                                                             ou
  CÁLCULO DO BM                      NFSe/infNFSe/DPS                  0,63    5,09    5,41   16,40                Nota 6                   1-15V2
                                                           vRedBCB
                                     /infDPS/valores/tri
                                                              M
                                     b/tribMun/BM/
                                                           vAjuste
                                     NFSe/infNFSe/DPS
                                                           BCISSQ
                                     /infDPS/valores/v
  TOTAL DE AJUSTES                                           N+
                                     AjusteBC/ +                       0,63    5,09   10,51   16,40                Nota 6                   1-15V2
  (DEDUÇÕES/REDUÇÕES)                                      vCalcAj
                                     NFSe/infNFSe/valo
                                                           usteBCI
                                     res/
                                                            SSQN
                                     NFSe/infNFSe/DPS
                                                           vDescInc
  DESCONTO INCONDICIONADO            /infDPS/valores/v                 0,63    5,09   15,62   16,40                Nota 6                   1-15V2
                                                             ond
                                     DescCondIncond/
                                     NFSe/infNFSe/valo
  BC ISSQN                                                   vBC       0,63    5,09    0,30   17,04                                         1-15V2
                                     res/
                                     NFSe/infNFSe/valo     pAliqApli
  ALÍQUOTA APLICADA                                                    0,63    5,09    5,41   17,04                                         1-2V2
                                     res/                      c
                                                                                                       Leiaute prevê 3 opções, que são
                                     NFSe/infNFSe/DPS
                                                                                                        indicadas pelos números 1 a 3.
  RETENÇÃO DO ISSQN                  /infDPS/valores/tri   tpRetISS    0,63    5,09   10,51   17,04                                          25
                                                                                                       Utilizar descrição destas opções.
                                     b/tribMun/               QN
                                                                                                                Ex.: Não Retido.
                                     NFSe/infNFSe/valo
  ISSQN APURADO                                            vISSQN      0,63    5,09   15,62   17,04                                         1-15V2
                                     res/
TRIBUTAÇÃO FEDERAL (EXCETO CBS)                                        0,63    5,09    0,30   17,69
                                     NFSe/infNFSe/DPS
  IRRF                               /infDPS/valores/tri   vRetIRRF    0,63    5,09    5,41   17,69                                         1-15V2
                                     b/tribFed/
                                     NFSe/infNFSe/DPS
  CONTRIBUIÇÃO PREVIDENCIÁRIA -
                                     /infDPS/valores/tri    vRetCP     0,63    5,09   10,51   17,69                                         1-15V2
  RETIDA
                                     b/tribFed/
                                     NFSe/infNFSe/DPS
                                     /infDPS/valores/tri
                                     b/tribFed/

                                     ou                    vRetCSL
                                                              L                                           Quando tpRetPisCofins = 1
                                     NFSe/infNFSe/DPS                                                 (PIS/COFINS Retido), este campo
                                     /infDPS/valores/tri      ou                                      retornará o somatório dos valores
  CONTRIBUIÇÕES SOCIAIS - RETIDAS    b/tribFed/ +                      0,63    5,09   15,62   17,69   informados nos campos vRetCSLL        1-15V2
                                     NFSe/infNFSe/DPS      vRetCSL                                       ,vPis e vCofins. Nos demais
                                     /infDPS/valores/tri   L + vPis                                     casos, o campo retornará o
                                     b/tribFed/piscofins      +                                       valor informado em vRetCSLL.
                                     /+                    vCofins
                                     NFSe/infNFSe/DPS
                                     /infDPS/valores/tri
                                     b/tribFed/piscofins
                                     /
                                                                                                         Quando tpRetPisCofins = 1
                                                                                                      (PIS/COFINS Retido), este campo
                                     NFSe/infNFSe/DPS                                                    retornará 0,00 (zero). Nos
                                     /infDPS/valores/tri                                                  demais casos, o campo
  PIS - DÉBITO APURAÇÃO PRÓPRIA                              vPis      0,63    5,09    0,30   18,34                                         1-15V2
                                     b/tribFed/piscofins                                               retornará o valor informado
                                     /                                                                            em vPis.

                                                                                                                   Nota 7
                                                                                                         Quando tpRetPisCofins = 1
                                                                                                      (PIS/COFINS Retido), este campo
                                     NFSe/infNFSe/DPS                                                    retornará 0,00 (zero). Nos
                                     /infDPS/valores/tri                                                  demais casos, o campo
  COFINS - DÉBITO APURAÇÃO PRÓPRIA                         vCofins     0,63    5,09    5,41   18,34                                         1-15V2
                                     b/tribFed/piscofins                                               retornará o valor informado
                                     /                                                                          em vCofins.

                                                                                                                    Nota 7
                                                                                                       Leiaute prevê 10 opções, que são
                                     NFSe/infNFSe/DPS
                                                                                                        indicadas pelos números 1 a 9.
  DESCRIÇÃO CONTRIB. SOCIAIS -       /infDPS/valores/tri
                                                           tpRetPis    0,63   10,19   10,51   18,34   Utilizar a descrição destas opções.    35
  RETIDAS                            b/tribFed/piscofins
                                                            Cofins                                    Ex.: PIS/COFINS/CSLL Não Retido.
                                     /
                                                                                                                    Nota 7
TRIBUTAÇÃO IBS / CBS                                                   0,63    5,09    0,30   18,99
                                     NFSe/infNFSe/DPS       CST +
  CST / CCLASSTRIB                   /infDPS/IBSCBS/v      cClassTri   0,63    5,09    5,41   18,99             nnn / nnnnnn                 12
                                     alores/trib/              b
                                                            cIndOp
                                     NFSe/infNFSe/DPS
                                                               +
                                     /infDPS/IBSCBS/                                                    Concatenar todos os campos:
                                                           cLocalida
  INDICADOR DE OPERAÇÃO / CÓDIGO     +                                                                  nnnnnn / nnnnnnn / ccc / CC.
                                                            deIncid
  IBGE INCIDÊNCIA / MUNICÍPIO        NFSe/infNFSe/IBS                  0,63   10,19   10,51   18,99   Concatenar o nome do município         56
                                                               +
  INCIDÊNCIA / SIGLA UF              CBS/ +                                                           com a respectiva UF da Tabela do
                                                           xLocalida
                                     NFSe/infNFSe/IBS                                                     IBGE. Ex.: Município / UF.
                                                            deIncid
                                     CBS/
                                                               +

                                      NFSe/infNFSe/DPS
                                      /infDPS/valores/v
                                      DescCondIncond/
                                                            vDescInc
                                      +                                                               Somatório de todos estes campos.
                                                              ond +
                                      NFSe/infNFSe/IBS
                                                             vCalcAj
                                      CBS/valores/ +                                                    O resultado do somatório dos
                                                            usteBCI
                                      NFSe/infNFSe/valo                                               componentes deste campo poderá
                                                             BSCBS
                                      res/ +                                                             ser positivo ou negativo, em
                                                                +
                                      NFSe/infNFSe/DPS                                                  decorrência da inclusão da tag
                                                             vISSQN
  AJUSTES DA BASE DE CÁLCULO          /infDPS/valores/tri               0,63   5,09    0,30   19,63    "vAjusteBCIBSCBSComExt". No       1-15V2
                                                            + vPIS +
                                      b/tribFed/piscofins                                              entanto, independentemente
                                                            vCOFINS
                                      /+                                                              de o valor apurado ser positivo
                                                                +
                                      NFSe/infNFSe/DPS                                                    ou negativo, deverá ser
                                                            (vAjuste
                                      /infDPS/valores/tri                                             apresentado no DANFSe sem a
                                                             BCIBSC
                                      b/tribFed/piscofins                                              respectiva indicação do sinal
                                                            BSComE
                                      /+                                                                          algébrico.
                                                               xt)
                                      NFSe/infNFSe/D
                                      PS/infDPS/valor
                                      es/vAjusteBC/
                                      NFSe/infNFSe/IBS
  BASE DE CÁLCULO APÓS AJUSTES                                vBC       0,63   5,09    5,41   19,63                                      1-15V2
                                      CBS/valores/
                                      NFSe/infNFSe/IBS
                                                            pRedAliq
                                      CBS/valores/uf/ +
                                                             UF +
                                      NFSe/infNFSe/IBS                                                                                   1-2V2 /
  RED. ALÍQUOTA IBS / RED. ALÍQUOTA                         pRedAliq
                                      CBS/valores/mun/                  0,63   5,09   10,51   19,63             %/%/%                    1-2V2 /
  CBS                                                        Mun +
                                      +                                                                                                   1-2V2
                                                            pRedAliq
                                      NFSe/infNFSe/IBS
                                                              CBS
                                      CBS/valores/fed/
                                      NFSe/infNFSe/IBS
                                                             pIBSUF
                                      CBS/valores/uf/ +                                                                                  1-2V2 /
  ALÍQUOTA - IBS UF / IBS MUN                                   +       0,63   5,09   15,62   19,63               %/%
                                      NFSe/infNFSe/IBS                                                                                    1-2V2
                                                            pIBSMun
                                      CBS/valores/mun/
                                      NFSe/infNFSe/IBS      pAliqEfet
  ALÍQ. EFETIVA MUNICIPAL - IBS                                         0,63   5,09    0,30   20,28                                      1-2V2
                                      CBS/valores/mun/        Mun
                                      NFSe/infNFSe/IBS
  VALOR APURADO MUNICIPAL - IBS       CBS/totCIBS/gIBS      vIBSMun     0,63   5,09    5,41   20,28                                      1-15V2
                                      /gIBSMunTot/
                                      NFSe/infNFSe/IBS      pAliqEfet
  ALÍQ. EFETIVA ESTADUAL - IBS                                          0,63   5,09   10,51   20,28                                      1-2V2
                                      CBS/valores/uf/          UF
                                      NFSe/infNFSe/IBS
  VALOR APURADO ESTADUAL - IBS        CBS/totCIBS/gIBS      vIBSUF      0,63   5,09   15,62   20,28                                      1-15V2
                                      /gIBSUFTot/
                                      NFSe/infNFSe/IBS
  VALOR TOTAL APURADO - IBS           CBS/totCIBS/gIBS      vIBSTot     0,63   5,09    0,30   20,93                                      1-15V2
                                      /
                                      NFSe/infNFSe/IBS
  ALÍQUOTA - CBS                                             pCBS       0,63   5,09    5,41   20,93                                      1-2V2
                                      CBS/valores/fed/
                                      NFSe/infNFSe/IBS      pAliqEfet
  ALÍQUOTA EFETIVA - CBS                                                0,63   5,09   10,51   20,93                                      1-2V2
                                      CBS/valores/fed/        CBS
                                      NFSe/infNFSe/IBS
  VALOR TOTAL APURADO - CBS           CBS/totCIBS/gCB        vCBS       0,63   5,09   15,62   20,93                                      1-15V2
                                      S/
SIMPLES NACIONAL                                                        0,63   5,09    0,30   21,57               Nota 5
                                      NFSe/infNFSe/IBS      vReceita
  RECEITA BRUTA NO SIMPLES NACIONAL                                     0,63   5,09    5,41   21,57               Nota 5                 1-15V2
                                      CBS/valores/          BrutaSN
                                      NFSe/infNFSe/IBS
  ALÍQ. TOTAL DO IBS NO SIMPLES
                                      CBS/totCIBS/gTrib     pIBSSN      0,63   5,09    0,30   22,22           Nota 5 e Nota 6            1-2V2
  NACIONAL
                                      SN/
                                      NFSe/infNFSe/IBS
  VALOR APURADO DO IBS NO SIMPLES
                                      CBS/totCIBS/gTrib     vIBSSN      0,63   5,09    5,41   22,22           Nota 5 e Nota 6            1-15V2
  NACIONAL
                                      SN/
                                      NFSe/infNFSe/IBS
  ALÍQ. DA CBS NO SIMPLES NACIONAL    CBS/totCIBS/gTrib     pCBSSN      0,63   5,09   10,51   22,22           Nota 5 e Nota 6            1-2V2
                                      SN/
                                      NFSe/infNFSe/IBS
  VALOR APURADO DA CBS NO SIMPLES
                                      CBS/totCIBS/gTrib     vCBSSN      0,63   5,09   15,62   22,22           Nota 5 e Nota 6            1-15V2
  NACIONAL
                                      SN/
VALOR TOTAL DA NFS-E                                                    0,67   5,09    0,30   22,87
                                      NFSe/infNFSe/DPS
  VALOR DA OPERAÇÃO / SERVIÇO         /infDPS/valores/v      vServ      0,67   5,09    5,41   22,87                                      1-15V2
                                      ServPrest/
                                      NFSe/infNFSe/DPS
                                                            vDescInc
  DESCONTO INCONDICIONADO             /infDPS/valores/v                 0,67   5,09   10,51   22,87                                      1-15V2
                                                              ond
                                      DescCondIncond/
                                      NFSe/infNFSe/DPS
                                                            vDescCo
  DESCONTO CONDICIONADO               /infDPS/valores/v                 0,67   5,09   15,62   22,87                                      1-15V2
                                                              nd
                                      DescCondIncond/
  TOTAL DAS RETENÇÕES (ISSQN /        NFSe/infNFSe/valo     vTotalRe
                                                                        0,67   5,09    0,30   23,56                                      1-15V2
  FEDERAIS)                           res/                     t
                                      NFSe/infNFSe/valo
  VALOR LÍQUIDO DA NFS-e                                      vLiq      0,67   5,09    5,41   23,56                                      1-15V2
                                      res/
                                      NFSe/infNFSe/IBS
                                      CBS/totCIBS/gIBS
                                      /+                    vIBSTot
  TOTAL DO IBS/CBS                                                      0,67   5,09   10,51   23,56                                      1-15V2
                                      NFSe/infNFSe/IBS      + vCBS
                                      CBS/totCIBS/gCB
                                      S/

                                                                                                                Se o grupo "IBSCBS"
                                                                                                         (NFSe/infNFSe/DPS/infDPS/) não
                                       NFSe/infNFSe/IBS                                                 for informado na DPS, então este
    VALOR LÍQUIDO DA NFS-e + IBS/CBS                          vTotNF     0,67    5,09   15,62   23,56                                          1-15V2
                                       CBS/totCIBS/                                                       campo do DANFSe refletirá o
                                                                                                           valor gerado em "vLiq" na
                                                                                                                      NFS-e.
  INFORMAÇÕES COMPLEMENTARES                                             0,39   20,40    0,30   24,25
                                                              xInfCom
                                       NFSe/infNFSe/DPS
                                                                  p+
                                       /infDPS/serv/infoC
                                                             chSubstd
                                       ompl/ +                                                             União de todos os campos de
                                                                  a+
                                       NFSe/infNFSe/DPS                                                   informações complementares.
                                                             docRef +
                                       /infDPS/subst +
                                                             cObra ou
                                       NFSe/infNFSe/DPS                                                     As informações devem ser
                                                              cCIB ou
                                       /infDPS/serv/infoC                                                descritas e dispostas na seguinte
                                                               CEP ou
                                       ompl/ +                                                             ordem: Inf. Cont.:; NFS-e
                                                             cEndPost
                                       NFSe/infNFSe/DPS                                                   Subst.: (Nota 8); Doc. Ref.:;
                                                                   +
                                       /infDPS/serv/obra                                                    Inf. Obra: (Nota 9); Inf.
                                                             inscImob
                                       /+                                                               Imóvel: (Nota 10); Insc. Imob.:
                                                                Fisc +
                                       NFSe/infNFSe/DPS                                                  (Nota 9 e Nota 10); Cod. Evt.:
                                                              cCIB ou
                                       /infDPS/IBSCBS/i                                                   (Nota 11); Doc. Tec.:; Núm.
                                                                CEP +
                                       movel/ +                                                           Ped.:; Item Ped.:; Inf. A. T.
                                                             inscImob
                                       NFSe/infNFSe/DPS                                                               Mun.:;
                                                                Fisc +
                                       /infDPS/serv/atvE
                                                              idAtvEvt
                                       vento/ +                                                         Obrigatoriamente, deve-se constar
                                                                   +
                                       NFSe/infNFSe/DPS                                                      a informação de Totais
                                                             idDocTec
                                       /infDPS/serv/infoC                                                 Aproximados dos Tributos
    INFORMAÇÕES COMPLEMENTARES                                     +     0,39   20,40    0,30   24,65                                          2000
                                       ompl/ +                                                                      (Nota 12).
                                                               xPed +
                                       NFSe/infNFSe/DPS
                                                              xItemPe
                                       /infDPS/serv/infoC                                                   As informações devem ser
                                                                  d+
                                       ompl/ +                                                              separadas por pipes ( | ).
                                                               xOutInf
                                       NFSe/infNFSe/DPS
                                                                   +
                                       /infDPS/serv/infoC                                                Todos os campos de informações
                                                             vTotTribF
                                       ompl/gItemPed/ +                                                 complementares, se preenchidos,
                                                                  ed,
                                       NFSe/infNFSe/ +                                                  devem ser exibidos por completo,
                                                              vTotTrib
                                       NFSe/infNFSe/DPS                                                 salvo o campo "xInfCom", que
                                                                 Est e
                                       /infDPS/valores/tri                                              deve ser abreviado priorizando
                                                              vTotTrib
                                       b/totTrib/vTotTrib                                                          os demais.
                                                               Mun ou
                                       / ou
                                                              pTotTrib
                                       NFSe/infNFSe/DPS                                                   Utilizar reticências (...), caso a
                                                                 Fed,
                                       /infDPS/valores/tri                                              descrição supere 1997 caracteres,
                                                              pTotTrib
                                       b/totTrib/pTotTrib                                               sem prejuízo à linha de “Totais
                                                                 Est e
                                       / ou                                                              Aproximados dos Tributos”,
                                                              pTotTrib
                                       NFSe/infNFSe/DPS                                                              que é fixa.
                                                               Mun ou
                                       /infDPS/valores/tri
                                                              pTotTrib
                                       b/totTrib/
                                                                  SN
  CANHOTO                                                                0,67   20,40    0,30   28,14                Nota 13
    DATA CIENTIFICAÇÃO                                                   0,67    5,09    0,30   28,14
    IDENTIFICAÇÃO E ASSINATURA                                           0,67    5,09    5,41   28,14
                                                             nNFSe +                                      Informar o id da NFS-e sem o
    Nº NFS-E / CHAVE NFS-E             NFSe/infNFSe/                     0,67   10,19   10,51   28,14                                           66
                                                                id                                        prefixo "NFS". Ex.: nnn / nnn

Notas:

   1. Esta linha poderá ser suprimida, ainda que existam dados dos respectivos campos no arquivo
XML;
   2. Caso não sejam informados dados de tomador/adquirente, destinatário e/ou intermediário da
operação, informar, nos respectivos blocos, apenas: "TOMADOR/ADQUIRENTE DA OPERAÇÃO
NÃO IDENTIFICADO NA NFS-e", "DESTINATÁRIO DA OPERAÇÃO NÃO IDENTIFICADO NA
NFS-e"      e/ou     "INTERMEDIÁRIO                  DA OPERAÇÃO                        NÃO      IDENTIFICADO                     NA NFS-e",
respectivamente. A altura mínima do bloco é de 0,32cm e a largura mínima é de 20,40cm. As coordenadas
(X/Y) dos blocos devem ser ajustadas conforme as informações preenchidas na NFS-e;
   3. Caso o destinatário da operação seja o próprio tomador/adquirente, informar, no bloco do
destinatário da operação, apenas: “O DESTINATÁRIO É O PRÓPRIO TOMADOR/ADQUIRENTE DA
OPERAÇÃO”, observado o disposto no item 2.3.2. A altura mínima do bloco é de 0,32cm e a largura

mínima é de 20,40cm. As coordenadas (X/Y) dos blocos devem ser ajustadas conforme as informações
preenchidas na NFS-e;
   4. Para as operações às quais não haja a incidência do ISSQN, informar, no bloco “Tributação
Municipal (ISSQN)”, apenas: “TRIBUTAÇÃO MUNICIPAL (ISSQN) - OPERAÇÃO NÃO SUJEITA
AO ISSQN”. A altura mínima do bloco é de 0,32cm e a largura mínima é de 20,40cm. As coordenadas
(X/Y) dos blocos devem ser ajustadas conforme as informações preenchidas na NFS-e;
   5. Caso o Prestador/Fornecedor não seja optante pelo regime do Simples Nacional, este bloco poderá
ser suprimido, conforme disposto no item 2.3.3;
   6. Esta linha poderá ser suprimida caso não existam dados em todos os campos da mesma linha no
arquivo XML;
   7. Esta linha será impressa para as NFS-e emitidas com data de competência até o final do
ano-calendário de 2026.
   8. Em caso de substituição da NFS-e, deve-se informar, no campo de informações complementares, a
chave de acesso da NFS-e substituída, conforme campo “chSubstda”, do leiaute da DPS/NFS-e. Esta
informação deverá ser disposta da seguinte forma: NFS-e Subst.: + chave de acesso da NFS-e substituída.
   9. Nos casos de obrigatoriedade de preenchimento do grupo Obra, deverão constar, no campo de
informações complementares, os dados informados no respectivo grupo do leiaute da DPS. Cada
informação deverá ser apresentada mediante a concatenação do texto "Inf. Obra - " com a descrição do
campo correspondente, seguida de dois-pontos (:) e do respectivo conteúdo. Exemplos: Inf. Obra - Cód.
Obra: "cObra"; Inf. Obra - CIB: "cCIB"; Inf. Obra - CEP: "CEP"; Inf. Obra - CEP Ext.: "cEndPost".
Quando informada, a inscrição imobiliária fiscal deverá ser apresentada no formato: Insc. Imob.:
"inscImobFisc".
   10. Nos casos de obrigatoriedade de preenchimento do grupo Imóvel, deverão constar, no campo de
informações complementares, os dados informados no respectivo grupo do leiaute da DPS. Cada
informação deverá ser apresentada mediante a concatenação do texto "Inf. Imóvel - " com a descrição do
campo correspondente, seguida de dois-pontos (:) e do respectivo conteúdo. Exemplos: Inf. Imóvel - CIB:
"cCIB"; Inf. Imóvel - CEP: "CEP". Quando informada, a inscrição imobiliária fiscal deverá ser
apresentada no formato: Insc. Imob.: "inscImobFisc".
   11. Nos casos de obrigatoriedade de preenchimento do grupo de Evento, deverá constar, no campo de
informações complementares, a identificação da atividade de evento, conforme campos “idAtvEvt”, do
leiaute da DPS/NFS-e. Esta informação deverá ser disposta da seguinte forma: Cod. Evt.: + respectiva
informação;

   12. Deve-se constar, obrigatoriamente, a informação de totais aproximados de tributos, que pode ser
preenchida com valores monetários ou percentuais, disposta da seguinte forma: "Totais Aproximados
dos Tributos cfe. Lei nº 12.741/2012: Federais: R$ ou % ; Estaduais: R$ ou % ; Municipais: R$ ou %";
ou “Alíquota no Simples Nacional: %”
   13. Bloco opcional;
   14. Os campos sem informações no XML devem ser preenchidos com um traço (-);

    2.4.5.1      Exemplos
       Nota 2:

       Nota 3:

       Nota 4:

   2.5.       Outros
   2.5.1      Cancelamento da NFS-e
       Quando do cancelamento da NFS-e, deverá constar no DANFSe marca d’água com a
descrição “CANCELADA”.
       A marca d’água será disposta na diagonal, impressa em formato normal, com tamanho
mínimo de cinquenta (50) pontos, fonte Arial e em cinza (K35), conforme modelo abaixo:

   2.5.2      Substituição da NFS-e
       Quando da substituição da NFS-e, deverá constar no DANFSe marca d’água com a
descrição “SUBSTITUÍDA”.
       A marca d’água será disposta na diagonal, impressa em formato normal, com tamanho
mínimo de cinquenta (50) pontos, fonte Arial e em cinza (K35), conforme modelo abaixo:

   2.5.3        Limitações da Impressora
       Se for necessária a utilização de uma margem superior ou inferior maior, devido às
limitações da impressora, a redução necessária poderá ser feita somente na altura do bloco de
“Informações Complementares” deslocando os campos seguintes para baixo pelo valor desta
redução.
```

## 3. DANFSe Especial

```text
       Para as operações que serão formalizadas por NFS-e e que são enquadradas como novos
fatos geradores, no campo de incidência do IBS e da CBS, mas que não eram operações
formalizadas por documento fiscal, será utilizado um modelo específico de DANFSe,
denominado DANFSe Especial, a ser especificado a seguir.

   3.1.         Campos do DANFSe Especial
       Os campos do DANFSe Especial deverão representar o conteúdo das respectivas TAG
XML da NFS e emitida. Não poderão ser impressas informações que não constem do arquivo
da NFS-e.
       Em alguns casos, o conteúdo dos campos poderá ser impresso em mais de uma linha
desde que a leitura possa ser feita de forma clara.
       O item 3.4.1 dessa Nota Técnica traz a sugestão de tamanhos a serem seguidos para cada
campo, que garantem a legibilidade prevista na legislação. Embora os tamanhos descritos no
item 3.4.1 não sejam obrigatórios, o DANFSe Especial deverá ser impresso conforme o modelo
permitido (previsto no item 3.2) e utilizando-se os tamanhos mínimos de fonte descritos no item
3.4.
       No mesmo sentido, a quantidade de caracteres para cada campo sugerida no item 3.4.1
não tem caráter obrigatório, podendo-se utilizar quantidade diversa, acrescida de reticências
(...), quando o campo não suportar a totalidade de caracteres do texto a ser inserido.
       Os campos a seguir seguirão as disposições dos respectivos itens do DANFSe Padrão:

            •   Chave de Acesso (2.1.1);
            •   Identificação da NFS-e (2.1.2);
            •   Dados do Fornecedor* (2.1.3);
            •   Dados do Adquirente* (2.1.4)
            •   Dados do Destinatário da Operação (2.1.5);

           •   Dados do Intermediário da Operação (2.1.6);
           •   Tributação Federal (Exceto CBS) (2.1.9);
           •   Tributação IBS/CBS (2.1.10);
           •   Simples Nacional (2.1.11);
           •   Canhoto (Opcional) (2.1.14);

       *No DANFSe Padrão, os referidos campos são denominados Dados do
Prestador/Fornecedor e Dados do Tomador/Adquirente.
       Por representar operações não sujeitas ao ISSQN, não será necessária a apresentação
do bloco de dados da Tributação Municipal (ISSQN) no DANFSe Especial. Da mesma
forma, não será exibida a informação "TRIBUTAÇÃO MUNICIPAL (ISSQN) - OPERAÇÃO
NÃO SUJEITA AO ISSQN" no corpo do documento, uma vez que essa condição já estará
identificada no seu cabeçalho, conforme disposto no item 3.4 dessa Nota Técnica.
       Adicionalmente, no DANFSe Especial, não será exibida a informação de Indicador
Municipal (Inscrição) para quaisquer dos participantes da NFS-e (Fornecedor, Adquirente, ou
Intermediário da Operação), ainda que essa informação esteja prevista nos respectivos blocos
do DANFSe Padrão.
       Especificamente para o DANFSe Especial, serão observadas as seguintes
especificações de campos:

   3.1.1       Dados da Operação / Fornecimento
       Deverá conter a identificação da operação, composta no mínimo por:

           •   Código de Tributação Nacional;
           •   Código da NBS;
           •   Local da Operação / Sigla UF / País;
           •   Descrição do Código de Tributação Nacional;
           •   Descrição do Código da NBS;
           •   Descrição do Código da Atividade do Simples Nacional*; e
           •   Descrição da Operação.

       * Ver nota 7 do item 3.4.1.

   3.1.2       Dados do(s) Imóvel(is) Objeto da Operação
      Deverá conter a identificação do(s) imóvel(is) objeto da operação*, composta no
mínimo por:

           •   Código IBGE / Município / Sigla UF*;
           •   Percentual de Copropriedade*;
           •   Valor Total da Operação com Bem Imóvel*;
           •   Valor Total do Desconto Incondicionado*;
           •   Valor Total do Desconto Condicionado*;
           •   CIB(s) / Endereço(s)**; e
           •   Inscrição(ões) Imobiliária(s)**;

      * Ver Nota 7 do item 3.4.1.

      ** Ver Nota 5 do item 3.4.1.

   3.1.3       Dados do(s) Bem(ns) Móvel(is) Objeto da Operação
      Deverá conter a identificação do(s) bem(ns) móvel(is) objeto da operação*, composta
no mínimo por:

           •   Código NCM do(s) Bem(ns) Móvel (is)**;
           •   Descrição do(s) Bem(ns) Móvel(is)**;
           •   Quantidade do(s) Bem(ns) Móvel**;

      * Ver Nota 7 do item 3.4.1.

      ** Ver Nota 6 do item 3.4.1.

   3.1.4       Dados das Operações de Condomínios
      Deverá conter a identificação das operações de condomínios*, composta no mínimo por:

           •   Data de Vencimento Original;
           •   Tipo(s) de Cobrança**;
           •   Descrição do(s) Tipo(s) de Cobrança**;
           •   Valor da(s) Cobrança(s)**;
           •   Tipo(s) de Desconto**;
           •   Descrição do(s) Tipo(s) de Desconto**;

           •   Valor do(s) Desconto(s)**;

       * Ver Nota 7 do item 3.4.1.

       ** Ver Nota 5 do item 3.4.1.

   3.1.5       Dados do Valor Total da NFS-e
       Deverá conter os dados do valor total da NFS-e, compostos por:

           •   Valor da Operação / Fornecimento;
           •   Desconto Incondicionado;
           •   Desconto Condicionado;
           •   Total das Retenções Federais;
           •   Valor Líquido da NFS-e;
           •   Total do IBS/CBS; e
           •   Valor Líquido da NFS-e + IBS/CBS;

   3.1.6       Dados de Informações Complementares
       Deverá conter os dados de informações complementares da NFS-e, compostos, quando
preenchidos, entre outros, por:

           •   Dados do bloco Informações Complementares;
           •   Totais Aproximados dos Tributos*;

       Obs.: Todos os campos de informações complementares, se preenchidos, devem ser
exibidos por completo, salvo o campo "xInfCom", que deve ser abreviado priorizando os
demais.

       * Ver Nota 10 do item 3.4.1.
   3.2.        Formulário
       As especificações quanto ao tamanho do papel, margem lateral no formulário, espessura
das linhas e sombreamentos deverão observar, no geral, o disposto no item 2.2 da presente Nota
Técnica.
       Especificamente com relação ao DANFSe Especial, deve ser utilizado o modelo de
DANFSe constante do Anexo II, cuja disposição dos campos deverá, obrigatoriamente,
observar o estabelecido no referido anexo.

   3.3.       Supressões e Modificações
       Observar, no que couber, as especificações dispostas no item 2.3 dessa Nota Técnica.

   3.4.       Padrões de Caracteres (Tipos de Fontes)
       Quanto aos padrões de caracteres, observar, no que couber, as especificações dispostas
no item 2.4 dessa Nota Técnica.
       Especificamente com relação ao DANFSe Especial, o conteúdo do bloco de cabeçalho
deverá observar as seguintes disposições:

          •   no    canto    esquerdo,    a   logomarca    da    NFS-e,    disponível    em:
              https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/logos-da-nfs-
              e/Logo%20-%20NFS-e%20-%20Horizontal.png/view;
          •   ao centro, a descrição “DANFSe Especial v1.0” e, logo abaixo, a identificação
              “Documento Auxiliar da NFS-e”, impressas em negrito, com tamanho de nove
              (9) pontos e fonte Arial;
          •   no canto direito, a expressão “Operação Não Sujeita ao ISSQN”, impressa em
              formato normal, com tamanho de 8 (oito) pontos; e o tipo de ambiente do
              Sistema Nacional NFS-e, impressos em formato normal, com tamanho de 6
              (seis) pontos; todos com fonte Microsoft Sans Serif.

Obs.: no cabeçalho, apenas no caso de NFS-e gerada para fins de teste em ambiente de
produção restrita (tag <tpAmb> = 2 – Homologação) deve ser incluída a expressão “NFS-e
SEM VALIDADE JURÍDICA”, impressa em negrito, com tamanho de nove (9) pontos, fonte
Arial e em vermelho sólido (M100/Y100), abaixo do título “Documento Auxiliar da NFS-e”,
conforme modelo abaixo:

          3.4.1          Tamanho dos Campos
          Esta seção apresenta a sugestão de tamanho e posição de cada campo do DANFSe Especial. Todas
as medidas estão em centímetros:
                  NOME                                                               Posição c/
                                                                      Tamanhos
                                                                                      relação à                                            Tam. do
                                     Caminho no XML        Campo       Mínimos                       Outros Campos / Observações
BLOCO                                                                                 margem                                               Campo
  CAMPO                                                               Alt.   Larg.   Esq.    Sup.
CABEÇALHO                                                             1,16   20,40    0,30    0,30
  LOGOMARCA DA NFS-e                                                  0,85    4,00    0,49    0,44
  QUADRO DA DESCRIÇÃO "DANFSe..."                                     1,16   10,19    5,41    0,30     Centralizar o texto no quadro.
  QUADRO "OPERAÇÃO NÃO SUJEITA..."                                    0,57    5,09   15,62    0,30
                                     NFSe/infNFSe/DPS/
  TIPO DE AMBIENTE                                          tpAmb     0,57    5,09   15,62    0,90                                            1
                                     infDPS/
DADOS DA NFS-e                                                        2,84   20,40    0,30    1,48
                                                                                                       Informar o id da NFS-e sem o
  CHAVE DE ACESSO DA NFS-E           NFSe/infNFSe/            id      0,77   15,30    0,30    1,48                                            50
                                                                                                              prefixo "NFS".
  NÚMERO DA NFS-e                    NFSe/infNFSe/          nNFSe     0,67    5,09    0,30    2,27                                            13
                                     NFSe/infNFSe/DPS/
  COMPETÊNCIA DA NFS-e                                     dCompet    0,67    5,09    5,41    2,27             DD/MM/AAAA                     10
                                     infDPS/
  DATA E HORA DA EMISSÃO DA NFS-E    NFSe/infNFSe/         dhProc     0,67    5,09   10,51    2,27       DD/MM/AAAA hh:mm:ss                  19
                                     NFSe/infNFSe/DPS/
  NÚMERO DA DPS                                             nDPS      0,67    5,09    0,30    2,96                                            15
                                     infDPS/
                                     NFSe/infNFSe/DPS/
  SÉRIE DA DPS                                              serie     0,67    5,09    5,41    2,96                                            5
                                     infDPS/
                                     NFSe/infNFSe/DPS/
  DATA E HORA DA EMISSÃO DA DPS                             dhEmi     0,67    5,09   10,51    2,96       DD/MM/AAAA hh:mm:ss                  19
                                     infDPS/
                                                                                                      Leiaute prevê 3 opções, que são
                                     NFSe/infNFSe/DPS/                                                 indicadas pelos números 1 a 3.
  EMITENTE DA NFS-E                                         tpEmit    0,67    5,09    0,30    3,65                                            13
                                     infDPS/                                                         Utilizar a descrição destas opções.
                                                                                                                 Ex.: Prestador.
                                                                                                        Utilizar a descrição das opções
                                                                                                       previstas no leiaute. Preencher
                                                                                                         com reticências (...), caso a
  SITUAÇÃO DA NFS-E                  NFSe/infNFSe/          cStat     0,67    5,09    5,41    3,65                                            40
                                                                                                      descrição supere 37 caracteres.
                                                                                                     Ex.: NFS-e de Decisão Judicial ou
                                                                                                                   Administ...
                                                                                                        Utilizar a descrição das opções
                                                                                                       previstas no leiaute. Preencher
                                     NFSe/infNFSe/DPS/
  FINALIDADE                                               finNFSe    0,67    5,09   10,51    3,65       com reticências (...), caso a        40
                                     infDPS/
                                                                                                      descrição supere 37 caracteres.
                                                                                                               Ex.: NFS-e regular.
  QUADRO DO QR CODE                                                   1,52    1,52   17,48    1,67
  QUADRO COMPLEMENTO QR CODE                                          0,68    4,72   15,80    3,36
FORNECEDOR                                                            0,63    5,09    0,30    4,34
                                                            CNPJ /
                                     NFSe/infNFSe/DPS/                                                     nn.nnn.nnn/nnnn-nn /            18 / 14 /
  CNPJ / CPF / NIF                                          CPF /     0,63    5,09    5,41    4,34
                                     infDPS/prest/                                                         nnn.nnn.nnn-nn / nnn               40
                                                             NIF
                                     NFSe/infNFSe/DPS/
  TELEFONE                                                   fone     0,63    5,09   15,62    4,34                                            20
                                     infDPS/prest/
                                                                                                      Preencher com reticências (...),
                                     NFSe/infNFSe/DPS/
  NOME / NOME EMPRESARIAL                                  xNome      0,63   10,19    0,30    4,99       caso a descrição supere 77           80
                                     infDPS/prest/
                                                                                                                 caracteres.
                                                                                                       Leiaute prevê a informação do
                                     NFSe/infNFSe/DPS/
                                                                                                     código do município com 7 dígitos
                                     infDPS/prest/end/e
                                                                                                        da Tabela do IBGE. Utilizar a
                                     ndNac/ ou             cMun ou
  MUNICÍPIO / SIGLA UF                                                0,63    5,09   10,51    4,99        descrição destes códigos.           37
                                     NFSe/infNFSe/DPS/     xCidade
                                                                                                      Concatenar o nome do município
                                     infDPS/prest/end/e
                                                                                                          com a respectiva UF. Ex.:
                                     ndExt/
                                                                                                               Município / UF.
                                     NFSe/infNFSe/DPS/
                                     infDPS/prest/end/e
                                                            cMun +                                        Concatenar os campos.
                                     ndNac/ ou
  CÓDIGO IBGE / CEP                                         CEP ou    0,63    5,09   15,62    4,99    Ex.: nnnnnnn / nn.nnn-nnn ou            21
                                     NFSe/infNFSe/DPS/
                                                           cEndPost                                   nnnnnnn / nnnnnnnnnnn (ext)
                                     infDPS/prest/end/e
                                     ndExt/
                                                                                                     Concatenar todos os campos do
                                                            xLgr,
                                                                                                     endereço. Ex.: ccc, ccc, ccc, ccc.
                                     NFSe/infNFSe/DPS/      nro,
  ENDEREÇO                                                            0,63   10,19    0,30    5,63   Preencher com reticências (...),         80
                                     infDPS/prest/end/      xCpl,
                                                                                                       caso a descrição supere 77
                                                           xBairro
                                                                                                           caracteres. Nota 1
                                     NFSe/infNFSe/DPS/
  EMAIL                                                     email     0,63   10,19   10,51    5,63                Nota 1                      80
                                     infDPS/prest/
                                                                                                      Leiaute prevê 3 opções, que são
                                                                                                       indicadas pelos números 1 a 3.
                                     NFSe/infNFSe/DPS/
  SIMPLES NACIONAL NA DATA DE                              opSimpN                                   Utilizar a descrição destas opções.
                                     infDPS/prest/regTri              0,63    5,09    0,30    6,28                                            40
  COMPETÊNCIA                                                 ac                                      Preencher com reticências (...),
                                     b/
                                                                                                          caso a descrição supere 37
                                                                                                        caracteres. Ex.: Não Optante.

                                                                                                        Leiaute prevê 3 opções, que são
                                                                                                         indicadas pelos números 1 a 3.
                                                                                                       Utilizar a descrição destas opções.
                                       NFSe/infNFSe/DPS/
  REGIME DE APURAÇÃO TRIBUTÁRIA PELO                         regApTri                                   Preencher com reticências (...),
                                       infDPS/prest/regTri              0,63   10,19   10,51    6,28                                            80
  SN                                                           bSN                                          caso a descrição supere 77
                                       b/
                                                                                                            caracteres. Ex.: Regime de
                                                                                                        apuração dos tributos federais e
                                                                                                        municipal pelo Simples Nacional.
                                                                                                        Leiaute prevê 3 opções, que são
                                                                                                         indicadas pelos números 1 a 3.
                                       NFSe/infNFSe/DPS/                                               Utilizar a descrição destas opções.
  REG. APUR. TRIBUTÁRIA PELO SN PARA                         regApIB
                                       infDPS/prest/regTri              0,63    5,09   15,62    6,28    Preencher com reticências (...),             40
  IBS/CBS                                                    SCBSSN
                                       b/                                                                   caso a descrição supere 37
                                                                                                            caracteres. Ex.: IBS e CBS
                                                                                                                apurados pelo SN.
ADQUIRENTE                                                              0,63    5,09    0,30    6,93                Nota 2
                                                              CNPJ /
                                       NFSe/infNFSe/DPS/                                                     nn.nnn.nnn/nnnn-nn /            18 / 14 /
  CNPJ / CPF / NIF                                            CPF /     0,63    5,09    5,41    6,93
                                       infDPS/toma/                                                          nnn.nnn.nnn-nn / nnn               40
                                                               NIF
                                       NFSe/infNFSe/DPS/
  TELEFONE                                                     fone     0,63    5,09   15,62    6,93                                            20
                                       infDPS/toma/
                                                                                                        Preencher com reticências (...),
                                       NFSe/infNFSe/DPS/
  NOME / NOME EMPRESARIAL                                     xNome     0,63   10,19    0,30    6,93       caso a descrição supere 77           80
                                       infDPS/toma/
                                                                                                                   caracteres.
                                                                                                         Leiaute prevê a informação do
                                       NFSe/infNFSe/DPS/
                                                                                                       código do município com 7 dígitos
                                       infDPS/toma/end/e
                                                                                                          da Tabela do IBGE. Utilizar a
                                       ndNac/ ou             cMun ou
  MUNICÍPIO / SIGLA UF                                                  0,63    5,09   10,51    7,57        descrição destes códigos.           37
                                       NFSe/infNFSe/DPS/     xCidade
                                                                                                        Concatenar o nome do município
                                       infDPS/toma/end/e
                                                                                                            com a respectiva UF. Ex.:
                                       ndExt/
                                                                                                                 Município / UF.
                                       NFSe/infNFSe/DPS/
                                       infDPS/toma/end/e
                                                              cMun +                                        Concatenar os campos.
                                       ndNac/ ou
  CÓDIGO IBGE / CEP                                           CEP ou    0,63    5,09   15,62    7,57    Ex.: nnnnnnn / nn.nnn-nnn ou            21
                                       NFSe/infNFSe/DPS/
                                                             cEndPost                                   nnnnnnn / nnnnnnnnnnn (ext)
                                       infDPS/toma/end/e
                                       ndExt/
                                                                                                       Concatenar todos os campos do
                                                              xLgr,
                                                                                                       endereço. Ex.: ccc, ccc, ccc, ccc.
                                       NFSe/infNFSe/DPS/      nro,
  ENDEREÇO                                                              0,63   10,19    0,30    7,57   Preencher com reticências (...),         80
                                       infDPS/toma/end/       xCpl,
                                                                                                         caso a descrição supere 77
                                                             xBairro
                                                                                                             caracteres. Nota 1
                                       NFSe/infNFSe/DPS/
  E-MAIL                                                      email     0,63   10,19   10,51    8,22                Nota 1                      80
                                       infDPS/toma/
DESTINATÁRIO DA OPERAÇÃO                                                0,63    5,09    0,30    8,87           Nota 2 e Nota 3
                                                              CNPJ /
                                       NFSe/infNFSe/DPS/                                                     nn.nnn.nnn/nnnn-nn /            18 / 14 /
  CNPJ / CPF / NIF                                            CPF /     0,63    5,09    5,41    8,87
                                       infDPS/dest/                                                          nnn.nnn.nnn-nn / nnn               40
                                                               NIF
                                       NFSe/infNFSe/DPS/
  TELEFONE                                                     fone     0,63    5,09   15,62    8,87                                            20
                                       infDPS/dest/
                                                                                                        Preencher com reticências (...),
                                       NFSe/infNFSe/DPS/
  NOME / NOME EMPRESARIAL                                     xNome     0,63   10,19    0,30    9,52       caso a descrição supere 77           80
                                       infDPS/dest/
                                                                                                                   caracteres.
                                                                                                         Leiaute prevê a informação do
                                       NFSe/infNFSe/DPS/
                                                                                                       código do município com 7 dígitos
                                       infDPS/dest/end/en
                                                                                                          da Tabela do IBGE. Utilizar a
                                       dNac/ ou              cMun ou
  MUNICÍPIO / SIGLA UF                                                  0,63    5,09   10,51    9,52        descrição destes códigos.           37
                                       NFSe/infNFSe/DPS/     xCidade
                                                                                                        Concatenar o nome do município
                                       infDPS/dest/end/en
                                                                                                            com a respectiva UF. Ex.:
                                       dExt/
                                                                                                                 Município / UF.
                                       NFSe/infNFSe/DPS/
                                       infDPS/dest/end/en
                                                              cMun +                                        Concatenar os campos.
                                       dNac/ ou
  CÓDIGO IBGE / CEP                                           CEP ou    0,63    5,09   15,62    9,52    Ex.: nnnnnnn / nn.nnn-nnn ou            21
                                       NFSe/infNFSe/DPS/
                                                             cEndPost                                   nnnnnnn / nnnnnnnnnnn (ext)
                                       infDPS/dest/end/en
                                       dExt/
                                                                                                       Concatenar todos os campos do
                                                              xLgr,
                                                                                                       endereço. Ex.: ccc, ccc, ccc, ccc.
                                       NFSe/infNFSe/DPS/      nro,
  ENDEREÇO                                                              0,63   10,19    0,30   10,16   Preencher com reticências (...),         80
                                       infDPS/dest/end/       xCpl,
                                                                                                         caso a descrição supere 77
                                                             xBairro
                                                                                                             caracteres. Nota 1
                                       NFSe/infNFSe/DPS/
  E-MAIL                                                      email     0,63   10,19   10,51   10,16                Nota 1                      80
                                       infDPS/dest/
INTERMEDIÁRIO DA OPERAÇÃO                                               0,63    5,09    0,30   10,82                Nota 2
                                                              CNPJ /
                                       NFSe/infNFSe/DPS/                                                     nn.nnn.nnn/nnnn-nn /            18 / 14 /
  CNPJ / CPF / NIF                                            CPF /     0,63    5,09    5,41   10,82
                                       infDPS/interm/                                                        nnn.nnn.nnn-nn / nnn               40
                                                               NIF
                                       NFSe/infNFSe/DPS/
  TELEFONE                                                     fone     0,63    5,09   15,62   10,82                                            20
                                       infDPS/interm/
                                                                                                        Preencher com reticências (...),
                                       NFSe/infNFSe/DPS/
  NOME / NOME EMPRESARIAL                                     xNome     0,63   10,19    0,30   10,82      caso a descrição supere 77            80
                                       infDPS/interm/
                                                                                                                  caracteres.
                                       NFSe/infNFSe/DPS/
                                                                                                         Leiaute prevê a informação do
                                       infDPS/interm/end/
                                                                                                       código do município com 7 dígitos
                                       endNac/ ou            cMun ou
  MUNICÍPIO / SIGLA UF                                                  0,63    5,09   10,51   11,46      da Tabela do IBGE. Utilizar a         37
                                       NFSe/infNFSe/DPS/     xCidade
                                                                                                           descrição destes códigos.
                                       infDPS/interm/end/
                                                                                                        Concatenar o nome do município
                                       endExt/

                                                                                                              com a respectiva UF. Ex.:
                                                                                                                  Município / UF.

                                         NFSe/infNFSe/DPS/
                                         infDPS/interm/end/
                                                                cMun +                                          Concatenar os campos.
                                         endNac/ ou
  CÓDIGO IBGE / CEP                                             CEP ou     0,63    5,09   15,62   11,46     Ex.: nnnnnnn / nn.nnn-nnn ou           21
                                         NFSe/infNFSe/DPS/
                                                               cEndPost                                     nnnnnnn / nnnnnnnnnnn (ext)
                                         infDPS/interm/end/
                                         endExt/
                                                                                                           Concatenar todos os campos do
                                                                 xLgr,
                                                                                                           endereço. Ex.: ccc, ccc, ccc, ccc.
                                         NFSe/infNFSe/DPS/       nro,
  ENDEREÇO                                                                 0,63   10,19    0,30   11,46    Preencher com reticências (...),        80
                                         infDPS/interm/end/      xCpl,
                                                                                                             caso a descrição supere 77
                                                                xBairro
                                                                                                                 caracteres. Nota 1
                                         NFSe/infNFSe/DPS/
  E-MAIL                                                        email      0,63   10,19   10,51   12,11                 Nota 1                     80
                                         infDPS/interm/
OPERAÇÃO / FORNECIMENTO                                                    0,63    5,09    0,30   12,75
                                         NFSe/infNFSe/DPS/
  CÓDIGO DE TRIBUTAÇÃO NACIONAL                                cTribNac    0,63    5,09    5,41   12,75                nn.nn.nn                    14
                                         infDPS/serv/cServ/
                                         NFSe/infNFSe/DPS/
  CÓDIGO DA NBS                                                 cNBS       0,63    5,09   10,51   12,75              n.nnnn.nn.nn                   9
                                         infDPS/serv/cServ/
                                                                                                          Concatenar o nome do município,
                                                                                                          a respectiva UF da Tabela do IBGE
                                         NFSe/infNFSe/ +       xLocPres
                                                                                                          e o nome do País. Ex.: Município /
                                         NFSe/infNFSe/DPS/      tacao +
  LOCAL DA PRESTAÇÃO / SIGLA UF / PAÍS                                     0,63    5,09   15,62   12,75     UF / País. Com relação ao país,        42
                                         infDPS/serv/locPres   cPaisPres
                                                                                                             utilizar o código de 2 dígitos,
                                         t/                      tacao
                                                                                                          conforme a Tabela de Países ISO.
                                                                                                                         Ex.: BR
                                                                                                           Utilizar reticências (...), caso a
  DESCRIÇÃO DO CÓDIGO DE TRIBUTAÇÃO      NFSe/infNFSe/DPS/                                                 descrição supere 77 caracteres.
                                                               xTribNac    0,38   10,19    0,30   13,40                                            80
  NACIONAL                               infDPS/serv/cServ/                                                 Obs.: Não há título (label)
                                                                                                             deste campo no DANFSe
                                                                                                           Utilizar reticências (...), caso a
                                                                                                           descrição supere 77 caracteres.
  DESCRIÇÃO DA NBS                       NFSe/infNFSe/          xNBS       0,38   10,19   10,51   13,40                                            80
                                                                                                            Obs.: Não há título (label)
                                                                                                             deste campo no DANFSe
                                                                                                            Leiaute prevê 9 opções, que são
                                                                                                          indicadas pelos números 07 a 14 e
                                                                                                             99. Utilizar a descrição destas
  CÓDIGO DA ATIVIDADE DO SIMPLES         NFSe/infNFSe/DPS/
                                                               cAtvSN      0,63   20,40    0,30   13,80     opções. Utilizar reticências (...),         170
  NACIONAL                               infDPS/serv/cServ/
                                                                                                              caso a descrição supere 167
                                                                                                                        caracteres.
                                                                                                                           Nota 7
                                         NFSe/infNFSe/DPS/     xDescSer                                      Utilizar reticências (...), caso a
  DESCRIÇÃO DA OPERAÇÃO                                                    0,63   20,40    0,30   14,46                                           1300
                                         infDPS/serv/cServ/       v                                        descrição supere 1297 caracteres.
IMÓVEIS OBJETO DA OPERAÇÃO                                                 0,63    5,09    0,30   15,10                 Nota 7
                                                                                                           Concatenar o código do município
                                                                                                          (nnnnnnn), o nome do município e
                                         NFSe/infNFSe/DPS/
                                                                                                             a respectiva UF da Tabela do
  CÓDIGO IBGE / MUNICÍPIO / SIGLA UF     infDPS/IBSCBS/imo      cMun       0,63   10,19    5,41   15,10                                            46
                                                                                                           IBGE. Ex.: 1234567 / Município /
                                         vel/
                                                                                                                          UF.
                                                                                                                        Nota 7
                                         NFSe/infNFSe/DPS/
                                                               dVencOri                                              DD/MM/AAAA
  DATA DE VENCIMENTO ORIGINAL            infDPS/IBSCBS/imo                 0,63    5,09   15,62   15,10                                            10
                                                                  g                                                    Nota 7
                                         vel/gLocacao/
                                         NFSe/infNFSe/DPS/                                                             nnn,nn%
                                                               pCopropr
  PERCENTUAL DE COPROPRIEDADE            infDPS/IBSCBS/imo                 0,63    5,09    0,30   15,10                                           1-3V2
                                                                iedade
                                         vel/gLocacao/                                                                  Nota 7
                                         NFSe/infNFSe/DPS/
  VALOR TOTAL DA OPERAÇÃO COM BEM
                                         infDPS/IBSCBS/imo     vTotOper    0,63    5,09    5,41   15,75                 Nota 7                    1-15V2
  IMÓVEL
                                         vel/gLocacao/
                                         NFSe/infNFSe/DPS/
  VALOR TOTAL DO DESCONTO                                      vDescInc
                                         infDPS/IBSCBS/imo                 0,63    5,09   10,51   15,75                 Nota 7                    1-15V2
  INCONDICIONADO                                                ondTot
                                         vel/gLocacao/
                                         NFSe/infNFSe/DPS/
  VALOR TOTAL DO DESCONTO                                      vDescCo
                                         infDPS/IBSCBS/imo                 0,63    5,09   15,62   15,75                 Nota 7                    1-15V2
  CONDICIONADO                                                  ndTot
                                         vel/gLocacao/
                                         NFSe/infNFSe/DPS/
                                                               cCIB ou                                     Concatenar todos os campos do
                                         infDPS/IBSCBS/imo
                                                                xLgr,                                      endereço. Ex.: ccc, ccc, ccc, ccc,
                                         vel/gUnidImob/ ou
                                                                 nro,                                       "CEP" nn.nnn-nnn. Preencher
  CIB(S) / ENDEREÇO(S)                   NFSe/infNFSe/DPS/                 0,63   15,28    0,30   15,75                                            80
                                                                xCpl,                                        com reticências (...), caso a
                                         infDPS/IBSCBS/imo
                                                               xBairro,                                    descrição supere 77 caracteres.
                                         vel/gUnidImob/end
                                                                 CEP                                              Nota 5 e Nota 7
                                         /
                                         NFSe/infNFSe/DPS/
                                                               inscImob
  INSCRIÇÃO(ÕES) IMOBILIÁRIA(S)          infDPS/IBSCBS/imo                 0,63    5,09   15,62   16,40            Nota 5 e Nota 7                 40
                                                                  Fisc
                                         vel/gUnidImob/
BENS MÓVEIS OBJETO DA OPERAÇÃO                                             0,63   20,40    0,30   17,05                 Nota 7
                                         NFSe/infNFSe/DPS/
                                                               cNCMBe                                                nnnn.nn.nn
  CÓDIGO NCM DO(S) BEM(NS) MÓVEL(IS)     infDPS/IBSCBS/ben                 0,63    5,09    0,30   17,69                                             8
                                                               mMovel                                              Nota 6 e Nota 7
                                         sMoveis/
                                         NFSe/infNFSe/DPS/                                                 Utilizar reticências (...), caso a
                                                               xNCMBe
  DESCRIÇÃO DO(S) BEM(NS) MÓVEL(IS)      infDPS/IBSCBS/ben                 0,63   10,19    5,41   17,69    descrição supere 77 caracteres.         80
                                                               mMovel
                                         sMoveis/                                                                  Nota 6 e Nota 7

                                       NFSe/infNFSe/DPS/
                                                              qtdNCMB
  QUANTIDADE DO(S) BEM(NS) MÓVEL(IS)   infDPS/IBSCBS/ben                  0,63    5,09   15,62   17,69           Nota 6 e Nota 7                 3
                                                              emMovel
                                       sMoveis/
OPERAÇÕES DE CONDOMÍNIOS                                                  0,63   15,28    0,30   18,34                 Nota 7
                                       NFSe/infNFSe/DPS/
                                                              dVencOri                                             DD/MM/AAAA
  DATA DE VENCIMENTO ORIGINAL          infDPS/IBSCBS/con                  0,63    5,09   15,62   18,34                                           8
                                                                 g                                                   Nota 7
                                       dominios/
                                       NFSe/infNFSe/DPS/
                                       infDPS/IBSCBS/con      tpCobran
  TIPO(S) DE COBRANÇA                                                     0,63    5,09    0,30   18,99           Nota 5 e Nota 7                40
                                       dominios/gCobranc         ca
                                       a/
                                       NFSe/infNFSe/DPS/
                                                                                                          Utilizar reticências (...), caso a
  DESCRIÇÃO DO(S) TIPO(S) DE           infDPS/IBSCBS/con      xTpCobr
                                                                          0,63   10,19    5,41   18,99    descrição supere 77 caracteres.       80
  COBRANÇA                             dominios/gCobranc       anca
                                                                                                                  Nota 5 e Nota 7
                                       a/
                                       NFSe/infNFSe/DPS/
                                       infDPS/IBSCBS/con      vCobranc
  VALOR DA(S) COBRANÇA(S)                                                 0,63    5,09   15,62   18,99           Nota 5 e Nota 7               1-15V2
                                       dominios/gCobranc         a
                                       a/
                                       NFSe/infNFSe/DPS/
                                       infDPS/IBSCBS/con      tpDescon
  TIPO(S) DE DESCONTO                                                     0,63    5,09    0,30   19,64           Nota 5 e Nota 7                40
                                       dominios/gDescont         to
                                       o/
                                       NFSe/infNFSe/DPS/
                                                                                                          Utilizar reticências (...), caso a
  DESCRIÇÃO DO(S) TIPO(S) DE           infDPS/IBSCBS/con      xTpDesc
                                                                          0,63   10,19    5,41   19,64    descrição supere 77 caracteres.       80
  DESCONTO                             dominios/gDescont        onto
                                                                                                                  Nota 5 e Nota 7
                                       o/
                                       NFSe/infNFSe/DPS/
                                       infDPS/IBSCBS/con      vDescont
  VALOR DO(S) DESCONTO(S)                                                 0,63    5,09   15,62   19,64           Nota 5 e Nota 7               1-15V2
                                       dominios/gDescont         o
                                       o/
TRIBUTAÇÃO FEDERAL (EXCETO CBS)                                           0,63    5,09    0,30   20,28
                                       NFSe/infNFSe/DPS/
  IRRF                                 infDPS/valores/trib/   vRetIRRF    0,63    5,09    5,41   20,28                                         1-15V2
                                       tribFed/
                                       NFSe/infNFSe/DPS/
  CONTRIBUIÇÃO PREVIDENCIÁRIA -
                                       infDPS/valores/trib/    vRetCP     0,63    5,09   10,51   20,28                                         1-15V2
  RETIDA
                                       tribFed/
                                       NFSe/infNFSe/DPS/
                                       infDPS/valores/trib/
                                       tribFed/
                                                              vRetCSL
                                       ou                        L                                           Quando tpRetPisCofins = 1
                                                                                                         (PIS/COFINS Retido), este campo
                                       NFSe/infNFSe/DPS/         ou                                      retornará o somatório dos valores
  CONTRIBUIÇÕES SOCIAIS - RETIDAS      infDPS/valores/trib/               0,63    5,09   15,62   20,28   informados nos campos vRetCSLL        1-15V2
                                       tribFed/ +             vRetCSL                                       ,vPis e vCofins. Nos demais
                                       NFSe/infNFSe/DPS/      L + vPis                                     casos, o campo retornará o
                                       infDPS/valores/trib/      +                                       valor informado em vRetCSLL.
                                       tribFed/piscofins/ +   vCofins
                                       NFSe/infNFSe/DPS/
                                       infDPS/valores/trib/
                                       tribFed/piscofins/
                                                                                                            Quando tpRetPisCofins = 1
                                                                                                         (PIS/COFINS Retido), este campo
                                                                                                            retornará 0,00 (zero). Nos
                                       NFSe/infNFSe/DPS/
                                                                                                             demais casos, o campo
  PIS - DÉBITO APURAÇÃO PRÓPRIA        infDPS/valores/trib/     vPis      0,63    5,09    0,30   20,94                                         1-15V2
                                                                                                          retornará o valor informado
                                       tribFed/piscofins/
                                                                                                                     em vPis.

                                                                                                                      Nota 8
                                                                                                            Quando tpRetPisCofins = 1
                                                                                                         (PIS/COFINS Retido), este campo
                                                                                                            retornará 0,00 (zero). Nos
                                       NFSe/infNFSe/DPS/
                                                                                                             demais casos, o campo
  COFINS - DÉBITO APURAÇÃO PRÓPRIA     infDPS/valores/trib/   vCofins     0,63    5,09    5,41   20,94                                         1-15V2
                                                                                                          retornará o valor informado
                                       tribFed/piscofins/
                                                                                                                     em vPis.

                                                                                                                       Nota 8
                                                                                                         Leiaute prevê 10 opções, que são
                                                                                                          indicadas pelos números 1 a 9.
                                       NFSe/infNFSe/DPS/                                                 Utilizar a descrição destas opções.
  DESCRIÇÃO CONTRIB. SOCIAIS -
                                       infDPS/valores/trib/   tpRetPis    0,63   10,19   10,51   20,94       Ex.: PIS/COFINS/CSLL Não           35
  RETIDAS
                                       tribFed/piscofins/      Cofins                                                   Retido.

                                                                                                                       Nota 8
TRIBUTAÇÃO IBS / CBS                                                      0,63    5,09    0,30   21,58
                                       NFSe/infNFSe/DPS/       CST +
  CST / CCLASSTRIB                     infDPS/IBSCBS/val      cClassTri   0,63    5,09    5,41   21,58             nnn / nnnnnn                 12
                                       ores/trib/                 b
                                                               cIndOp
                                       NFSe/infNFSe/DPS/          +
                                                                                                           Concatenar todos os campos:
                                       infDPS/IBSCBS/ +       cLocalida
  INDICADOR DE OPERAÇÃO / CÓDIGO                                                                           nnnnnn / nnnnnnn / ccc / CC.
                                       NFSe/infNFSe/IBSC       deIncid
  IBGE INCIDÊNCIA / MUNICÍPIO                                             0,63   10,19   10,51   21,58   Concatenar o nome do município         56
                                       BS/ +                      +
  INCIDÊNCIA / SIGLA UF                                                                                  com a respectiva UF da Tabela do
                                       NFSe/infNFSe/IBSC      xLocalida
                                                                                                             IBGE. Ex.: Município / UF.
                                       BS/                     deIncid
                                                                  +

                                      NFSe/infNFSe/DPS/      vDescInc
                                      infDPS/valores/vDe       ond +
                                                                                                        Somatório de todos estes campos.
                                      scCondIncond/ +        vCalcAju
                                      NFSe/infNFSe/IBSC      steBCIBS
                                                                                                          O resultado do somatório dos
                                      BS/valores/ +            CBS +
                                                                                                        componentes deste campo poderá
                                      NFSe/infNFSe/IB         vCalcAj
                                                                                                           ser positivo ou negativo, em
                                      SCBS/valores/ +        usteBCL
                                                                                                          decorrência da inclusão da tag
                                      NFSe/infNFSe/DPS/       ocImov
  AJUSTES DA BASE DE CÁLCULO                                             0,63    5,09    0,30   22,22    "vAjusteBCIBSCBSComExt". No       1-15V2
                                      infDPS/valores/trib/      eis +
                                                                                                         entanto, independentemente
                                      tribFed/piscofins/ +     vPIS +
                                                                                                        de o valor apurado ser positivo
                                      NFSe/infNFSe/DPS/      vCOFINS
                                                                                                            ou negativo, deverá ser
                                      infDPS/valores/trib/        +
                                                                                                        apresentado no DANFSe sem a
                                      tribFed/piscofins/ +   (vAjuste
                                                                                                         respectiva indicação do sinal
                                      NFSe/infNFSe/D          BCIBSC
                                                                                                                    algébrico.
                                      PS/infDPS/valor        BSComE
                                      es/vAjusteBC/              xt)
                                      NFSe/infNFSe/IBSC
  BASE DE CÁLCULO APÓS AJUSTES                                 vBC       0,63    5,09    5,41   22,22                                      1-15V2
                                      BS/valores/
                                      NFSe/infNFSe/IBSC      pRedAliq
                                      BS/valores/uf/ +        UF +
                                                                                                                                           1-2V2 /
  RED. ALÍQUOTA IBS / RED. ALÍQUOTA   NFSe/infNFSe/IBSC      pRedAliq
                                                                         0,63    5,09   10,51   22,22             %/%/%                    1-2V2 /
  CBS                                 BS/valores/mun/ +       Mun +
                                                                                                                                            1-2V2
                                      NFSe/infNFSe/IBSC      pRedAliq
                                      BS/valores/fed/          CBS

                                      NFSe/infNFSe/IBSC
                                                              pIBSUF
                                      BS/valores/uf/ +                                                                                     1-2V2 /
  ALÍQUOTA - IBS UF / IBS MUN                                    +       0,63    5,09   15,62   22,22               %/%
                                      NFSe/infNFSe/IBSC                                                                                     1-2V2
                                                             pIBSMun
                                      BS/valores/mun/
                                      NFSe/infNFSe/IBSC      pAliqEfet
  ALÍQ. EFETIVA MUNICIPAL - IBS                                          0,63    5,09    0,30   22,87                                      1-2V2
                                      BS/valores/mun/          Mun
                                      NFSe/infNFSe/IBSC
  VALOR APURADO MUNICIPAL - IBS       BS/totCIBS/gIBS/g      vIBSMun     0,63    5,09    5,41   22,87                                      1-15V2
                                      IBSMunTot/
                                      NFSe/infNFSe/IBSC      pAliqEfet
  ALÍQ. EFETIVA ESTADUAL - IBS                                           0,63    5,09   10,51   22,87                                      1-2V2
                                      BS/valores/uf/            UF
                                      NFSe/infNFSe/IBSC
  VALOR APURADO ESTADUAL - IBS        BS/totCIBS/gIBS/g      vIBSUF      0,63    5,09   15,62   22,87                                      1-15V2
                                      IBSUFTot/
                                      NFSe/infNFSe/IBSC
  VALOR TOTAL APURADO - IBS                                  vIBSTot     0,63    5,09    0,30   23,52                                      1-15V2
                                      BS/totCIBS/gIBS/
                                      NFSe/infNFSe/IBSC
  ALÍQUOTA - CBS                                              pCBS       0,63    5,09    5,41   23,52                                      1-2V2
                                      BS/valores/fed/
                                      NFSe/infNFSe/IBSC      pAliqEfet
  ALÍQUOTA EFETIVA - CBS                                                 0,63    5,09   10,51   23,52                                      1-2V2
                                      BS/valores/fed/          CBS
                                      NFSe/infNFSe/IBSC
  VALOR TOTAL APURADO - CBS                                   vCBS       0,63    5,09   15,62   23,52                                      1-15V2
                                      BS/totCIBS/gCBS/
SIMPLES NACIONAL                                                         0,63    5,09    0,30   24,17               Nota 4
                                      NFSe/infNFSe/IBSC      vReceita
  RECEITA BRUTA NO SIMPLES NACIONAL                                      0,63    5,09    5,41   24,17               Nota 4                 1-15V2
                                      BS/valores/            BrutaSN
                                      NFSe/infNFSe/IBSC
  ALÍQ. TOTAL DO IBS NO SIMPLES
                                      BS/totCIBS/gTribS      pIBSSN      0,63    5,09    0,30   24,82          Nota 4 e Nota 7             1-2V2
  NACIONAL
                                      N/
                                      NFSe/infNFSe/IBSC
  VALOR APURADO DO IBS NO SIMPLES
                                      BS/totCIBS/gTribS      vIBSSN      0,63    5,09    5,41   24,82          Nota 4 e Nota 7             1-15V2
  NACIONAL
                                      N/
                                      NFSe/infNFSe/IBSC
  ALÍQ. DA CBS NO SIMPLES NACIONAL    BS/totCIBS/gTribS      pCBSSN      0,63    5,09   10,51   24,82          Nota 4 e Nota 7             1-2V2
                                      N/
                                      NFSe/infNFSe/IBSC
  VALOR APURADO DA CBS NO SIMPLES
                                      BS/totCIBS/gTribS      vCBSSN      0,63    5,09   15,62   24,82          Nota 4 e Nota 7             1-15V2
  NACIONAL
                                      N/
VALOR TOTAL DA NFS-E                                                     0,67    5,09    0,30   25,47
                                      NFSe/infNFSe/DPS/
  VALOR DA OPER. / FORNECIMENTO       infDPS/valores/vSe      vServ      0,67    5,09    5,41   25,47                                      1-15V2
                                      rvPrest/
                                      NFSe/infNFSe/DPS/
                                                             vDescInc
  DESCONTO INCONDICIONADO             infDPS/valores/vDe                 0,67    5,09   10,51   25,47                                      1-15V2
                                                               ond
                                      scCondIncond/
                                      NFSe/infNFSe/DPS/
                                                             vDescCo
  DESCONTO CONDICIONADO               infDPS/valores/vDe                 0,67    5,09   15,62   25,47                                      1-15V2
                                                               nd
                                      scCondIncond/
                                      NFSe/infNFSe/valor     vTotalRe
  TOTAL DAS RETENÇÕES FEDERAIS                                           0,67    5,09    0,30   26,15                                      1-15V2
                                      es/                       t
                                      NFSe/infNFSe/valor
  VALOR LÍQUIDO DA NFS-e                                       vLiq      0,67    5,09    5,41   26,15                                      1-15V2
                                      es/
                                      NFSe/infNFSe/IBSC
                                      BS/totCIBS/gIBS/
                                                             vIBSTot
  TOTAL DO IBS/CBS                    +                                  0,67    5,09   10,51   26,15
                                                             + vCBS
                                      NFSe/infNFSe/IBSC
                                      BS/totCIBS/gCBS/
                                      NFSe/infNFSe/IBSC
  VALOR LÍQUIDO DA NFS-E + IBS/CBS                           vTotNF      0,67    5,09   15,62   26,15                                      1-15V2
                                      BS/totCIBS/
INFORMAÇÕES COMPLEMENTARES                                               0,39   20,40    0,30   26,84

                                                                                                    União de todos os campos de
                                                                                                   informações complementares.
                               NFSe/infNFSe/DPS/
                               infDPS/serv/infoCo
                                                      xInfCom                                       As informações devem ser
                               mpl/ +
                                                         p+                                      descritas e dispostas na seguinte
                               NFSe/infNFSe/DPS/
                                                      chSubstd                                     ordem: Inf. Cont.:; NFS-e
                               infDPS/subst +
                                                         a+                                       Subst.: (Nota 9); Doc. Ref.:;
                               NFSe/infNFSe/DPS/
                                                      docRef +                                    Doc. Tec.:; Núm. Ped.:; Item
                               infDPS/serv/infoCo
                                                      idDocTec                                                 Ped.:;
                               mpl/ +
                                                          +
                               NFSe/infNFSe/DPS/
                                                        xPed +                                      Obrigatoriamente, deve-se
                               infDPS/serv/infoCo
                                                       xItemPe                                    constar a informação de Totais
                               mpl/ +
                                                         d+                                        Aproximados dos Tributos
                               NFSe/infNFSe/DPS/
                                                                                                            (Nota 10).
                               infDPS/serv/infoCo
                                                      vTotTribF
                               mpl/ +
  INFORMAÇÕES COMPLEMENTARES                              ed,     0,39   20,40    0,30   27,25       As informações devem ser           2000
                               NFSe/infNFSe/DPS/
                                                       vTotTrib                                      separadas por pipes ( | ).
                               infDPS/serv/infoCo
                                                        Est e
                               mpl/gItemPed/ +
                                                       vTotTrib                                       Todos os campos de
                               NFSe/infNFSe/DPS/
                                                       Mun ou                                    informações complementares,
                               infDPS/valores/trib/
                                                      pTotTrib                                     se preenchidos, devem ser
                               totTrib/vTotTrib/
                                                         Fed,                                    exibidos por completo, salvo o
                               ou
                                                      pTotTrib                                    campo "xInfCom", que deve
                               NFSe/infNFSe/DPS/
                                                        Est e                                     ser abreviado priorizando os
                               infDPS/valores/trib/
                                                      pTotTrib                                              demais.
                               totTrib/pTotTrib/
                                                       Mun ou
                               ou
                                                      pTotTrib                                     Utilizar reticências (...), caso a
                               NFSe/infNFSe/DPS/
                                                          SN                                     descrição supere 1997 caracteres,
                               infDPS/valores/trib/
                                                                                                 sem prejuízo à linha de “Totais
                               totTrib/
                                                                                                  Aproximados dos Tributos”,
                                                                                                              que é fixa.
CANHOTO                                                           0,67   20,40    0,30   28,14                Nota 11
  DATA CIENTIFICAÇÃO                                              0,67    5,09    0,30   28,14
  IDENTIFICAÇÃO E ASSINATURA                                      0,67    5,09    5,41   28,14
                                                      nNFSe +                                      Informar o id da NFS-e sem o
  Nº NFS-E / CHAVE NFS-E       NFSe/infNFSe/                      0,67   10,19   10,51   28,14                                          66
                                                         id                                        prefixo "NFS". Ex.: nnn / nnn

Notas:
   1. Esta linha poderá ser suprimida, ainda que existam dados dos respectivos campos no
arquivo XML;
   2. Caso não sejam informados dados de tomador/adquirente, destinatário e/ou intermediário
da operação, informar, nos respectivos blocos, apenas: "TOMADOR/ADQUIRENTE DA
OPERAÇÃO NÃO IDENTIFICADO NA NFS-e", "DESTINATÁRIO DA OPERAÇÃO NÃO
IDENTIFICADO         NA      NFS-e"     e/ou    "INTERMEDIÁRIO        DA     OPERAÇÃO         NÃO
IDENTIFICADO NA NFS-e", respectivamente. A altura mínima do bloco é de 0,32cm e a largura
mínima é de 20,40cm. As coordenadas (X/Y) dos blocos devem ser ajustadas conforme as
informações preenchidas na NFS-e;
   3. Caso o destinatário da operação seja o próprio tomador/adquirente, informar, no bloco do
destinatário    da    operação,       apenas:    “O    DESTINATÁRIO          É     O     PRÓPRIO
TOMADOR/ADQUIRENTE DA OPERAÇÃO”. A altura mínima do bloco é de 0,32cm e a
largura mínima é de 20,40cm. As coordenadas (X/Y) dos blocos devem ser ajustadas conforme
as informações preenchidas na NFS-e;
   4. Caso o Prestador/Fornecedor não seja optante pelo regime do Simples Nacional, este bloco
poderá ser suprimido, conforme disposto no item 2.3.3;
   5. O campo permite a inclusão de até 5 (cinco) registros, devendo cada registro ser apresentado
em uma linha distinta. Caso existam mais de 5 (cinco) registros, deverão ser exibidos apenas os
cinco primeiros e, na linha imediatamente subsequente, a indicação "(...)", sinalizando a existência
de informações adicionais;
   6. O campo permite a inclusão de até 10 (dez) registros, devendo cada registro ser apresentado
em uma linha distinta. Caso existam mais de 10 (dez) registros, deverão ser exibidos apenas os
dez primeiros e, na linha imediatamente subsequente, a indicação "(...)", sinalizando a existência
de informações adicionais;
   7. Esta linha poderá ser suprimida caso não existam dados em todos os campos da mesma
linha no arquivo XML;
   8. Esta linha será impressa para as NFS-e emitidas com data de competência até o final do
ano-calendário de 2026;
   9. Em caso de substituição da NFS-e, deve-se informar, no campo de informações
complementares, a chave de acesso da NFS-e substituída, conforme campo “chSubstda”, do
leiaute da DPS/NFS-e. Esta informação deverá ser disposta da seguinte forma: NFS-e Subst.: +
chave de acesso da NFS-e substituída;

   10. Deve-se constar, obrigatoriamente, a informação de totais aproximados de tributos, que
pode ser preenchida com valores monetários ou percentuais, disposta da seguinte forma: "Totais
Aproximados dos Tributos cfe. Lei nº 12.741/2012: Federais: R$ ou % ; Estaduais: R$ ou % ;
Municipais: R$ ou %"; ou “Alíquota no Simples Nacional: %”;
   11. Bloco opcional;
   12. Os campos sem informações no XML devem ser preenchidos com um traço (-).

    3.4.1.1      Exemplos
       Observar, no que couber, os exemplos dispostos no item 2.4.5.1 dessa Nota Técnica.

    Exemplos específicos para o DANFSe Especial:
    Nota 5:

       a) Bloco “Imóveis Objeto da Operação”

       b) Bloco “Imóveis Objeto da Operação” c/c “Operações de Condomínios”

       Obs.: Nesse exemplo, a linha com as informações de percentual de copropriedade e
       valores da operação foi suprimida, uma vez que, para operações de condomínios
       (“cTribNac” 99.05), os campos relacionados ao grupo “gLocacao” não são preenchidos
       na DPS.

        Nota 6:

       3.5    Outros
       As especificações para o DANFSe Especial quanto ao cancelamento da NFS-e, substituição
da NFS-e e as limitações da impressora observarão o disposto no item 2.5 dessa nota técnica.

                                CARLOS EDUARDO BURKLE
                            Auditor Fiscal de Tributos – Londrina/PR
     Secretário-Executivo da Secretaria-Executiva do Comitê Gestor da Nota Fiscal de Serviço
                          Eletrônica de Padrão Nacional (SE/CGNFS-e)
```

## Anexo I – Modelo de DANFSe Padrão

```text
OBS: Não imprimir os asteriscos. Eles são somente indicadores das notas abaixo.
* Esta linha poderá ser suprimida, ainda que existam dados dos respectivos campos no arquivo
XML.

** Esta linha poderá ser suprimida caso não existam dados em todos os campos da mesma
linha no arquivo XML
*** Esta linha será impressa para as NFS-e emitidas com data de competência até o final do
ano-calendário de 2026.
**** Bloco de Canhoto. Opcional.
```

## Anexo II – Modelo de DANFSe Especial

```text
OBS: Não imprimir os asteriscos. Eles são somente indicadores das notas abaixo.
* Esta linha poderá ser suprimida, ainda que existam dados dos respectivos campos no arquivo
XML.

** Esta linha poderá ser suprimida caso não existam dados em todos os campos da mesma
linha no arquivo XML
*** Esta linha será impressa para as NFS-e emitidas com data de competência até o final do
ano-calendário de 2026.
**** Bloco de Canhoto. Opcional.
```
