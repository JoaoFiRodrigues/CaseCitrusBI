import pandas as pd
import requests
import numpy as np
df = pd.read_csv('C:/case-bi-citros/data/producao_citros_bruto.csv')
df['municipio'] = (
    df['municipio']
    .str.strip()
    .str.title()
)

df.replace(['-', '', 'null'], np.nan, inplace=True)

colunas = [
    'qtd_produzida_ton',
    'area_colhida_ha',
    'valor_producao_reais'
]

for col in colunas:
    df[col] = pd.to_numeric(df[col], errors='coerce')

df = df[
    (df['qtd_produzida_ton'] > 0) &
    (df['area_colhida_ha'] > 0)
]

ufs = [
    'AC','AL','AP','AM','BA','CE','DF','ES','GO',
    'MA','MT','MS','MG','PA','PB','PR','PE','PI',
    'RJ','RN','RS','RO','RR','SC','SP','SE','TO'
]

dados_municipios = []

for uf in ufs:

    try:

        url = f'https://servicodados.ibge.gov.br/api/v1/localidades/estados/{uf}/municipios'

        response = requests.get(url, timeout=30)

        municipios = response.json()

        print(f'UF {uf} carregada com sucesso')

        for m in municipios:

            dados_municipios.append({
                'cod_municipio_ibge': m['id'],
                'municipio': m['nome'].title(),

                'mesorregiao': (
                    m['microrregiao']['mesorregiao']['nome']
                    if m.get('microrregiao')
                    else None
                ),

                'regiao_brasil': (
                    m['microrregiao']['mesorregiao']['UF']['regiao']['nome']
                    if m.get('microrregiao')
                    else None
                ),

                'uf': uf
            })

    except Exception as e:
        print(f'Erro na UF {uf}: {e}')
df_municipios = pd.DataFrame(dados_municipios)

df_final = df.merge(
    df_municipios,
    on=['municipio', 'uf'],
    how='left'
)
df_final = df_final.dropna(subset=['cod_municipio_ibge'])

df_final['produtividade_ton_ha'] = (
    df_final['qtd_produzida_ton'].astype(float) /
    df_final['area_colhida_ha'].astype(float)
)
df_final = df_final[
    (df_final['produtividade_ton_ha'] > 0) &
    (df_final['produtividade_ton_ha'] < 100)
]
df_final['produtividade_ton_ha'] = (
    df_final['produtividade_ton_ha']
    .round(2)
)

fato_producao = df_final[[
    'cod_municipio_ibge',
    'cod_produto',
    'produto',
    'ano',
    'qtd_produzida_ton',
    'area_colhida_ha',
    'valor_producao_reais',
    'produtividade_ton_ha'
]]

dim_municipio = df_final[[
    'cod_municipio_ibge',
    'municipio',
    'uf',
    'estado',
    'mesorregiao',
    'regiao_brasil'
]].drop_duplicates()

fato_producao.to_csv(
    'C:/case-bi-citros/data/fato_producao.csv',
    index=False,
    encoding='utf-8-sig'
)

dim_municipio.to_csv(
    'C:/case-bi-citros/data/dim_municipio.csv',
    index=False,
    encoding='utf-8-sig'
)

print('Arquivos gerados com sucesso!')

print(df_municipios.head())
print(df.head())

