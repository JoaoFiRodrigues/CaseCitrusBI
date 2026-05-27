# Case Técnico | Analista de Business Intelligence

## Objetivo

Este projeto foi desenvolvido como solução para o case técnico de Analista de Business Intelligence, utilizando dados de produção de citros no Brasil entre 2015 e 2023.

O objetivo do projeto foi construir um fluxo completo de tratamento, integração, modelagem e visualização de dados, permitindo analisar:

* Evolução da produção nacional de citros
* Produtividade agrícola por estado e produto
* Distribuição geográfica da produção
* Indicadores estratégicos para apoio à tomada de decisão

---

# Tecnologias Utilizadas

* Python
* Pandas
* Requests
* Power BI
* SQL

---

# Estrutura do Projeto

```text
case-bi-citros
│
├── data/
│   ├── producao_citros_bruto.csv
│   ├── fato_producao.csv
│   └── dim_municipio.csv
│
├── transformation/
│   └── tratamento_dados.py
│
├── sql/
│   └── modelo.sql
│
├── dashboard/
│   └── citrus_dashboard.pbix
│
├── docs/
│   └── screenshot_dashboard.png
│
└── README.md
```

---

# Etapas do Projeto

## 1. Tratamento dos Dados

O arquivo CSV original possuía inconsistências propositalmente inseridas para avaliação do processo de limpeza e transformação dos dados.

### Problemas tratados

* Municípios com capitalização inconsistente
* Valores ausentes representados por:

  * "-"
  * strings vazias
  * valores nulos
* Registros com área colhida zerada e produção preenchida
* Problemas de encoding/accentuação
* Registros da API com estruturas nulas

### Tratamentos realizados

* Padronização dos nomes dos municípios utilizando `.str.title()`
* Conversão de valores inválidos para `NaN`
* Conversão de colunas numéricas
* Remoção de registros inválidos
* Exportação em UTF-8 para compatibilidade com Power BI

---

# Integração com API do IBGE

Foi utilizada a API pública de localidades do IBGE para enriquecimento geográfico dos dados.

Endpoint utilizado:

https://servicodados.ibge.gov.br/api/v1/localidades/estados/{UF}/municipios

Foram realizadas requisições para todas as UFs do Brasil, consolidando:

* Código IBGE do município
* Nome do município
* Mesorregião
* Região do Brasil

---

# Modelagem dos Dados

O modelo foi estruturado em formato dimensional simples.

## Tabela fato_producao

Contém os indicadores quantitativos da produção agrícola.

Campos principais:

* cod_municipio_ibge
* cod_produto
* produto
* ano
* qtd_produzida_ton
* area_colhida_ha
* valor_producao_reais
* produtividade_ton_ha

### Métrica derivada

```text
produtividade_ton_ha =
qtd_produzida_ton / area_colhida_ha
```

---

## Tabela dim_municipio

Tabela dimensional contendo os atributos geográficos.

Campos:

* cod_municipio_ibge
* municipio
* uf
* estado
* mesorregiao
* regiao_brasil

---

# Dashboard Power BI

O painel foi desenvolvido com foco em clareza visual, storytelling e tomada de decisão.

## Recursos implementados

* KPIs principais

  * Produção total
  * Área colhida total
  * Produtividade média

* Filtros dinâmicos

  * Ano
  * Produto
  * Estado

* Série temporal da evolução da produção

* Análise de produtividade por estado

* Visualização geográfica da produção

---

# Decisões Técnicas

* Registros com produção ou área inválida foram removidos para garantir confiabilidade analítica
* Foi adotado modelo dimensional simples para facilitar análise no Power BI
* Os arquivos CSV finais foram exportados em UTF-8 para evitar problemas de acentuação
* Foram tratados erros de timeout e dados nulos durante o consumo da API do IBGE

# Resultado Final

O projeto entrega um fluxo completo de engenharia e análise de dados, incluindo:

* Limpeza e transformação
* Consumo de API
* Modelagem dimensional
* Dashboard analítico
* Storytelling visual

