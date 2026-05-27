CREATE TABLE dim_municipio (
    cod_municipio_ibge BIGINT PRIMARY KEY,
    municipio VARCHAR(255),
    uf VARCHAR(2),
    estado VARCHAR(255),
    mesorregiao VARCHAR(255),
    regiao_brasil VARCHAR(255)
);

CREATE TABLE fato_producao (
    cod_municipio_ibge BIGINT,
    cod_produto INT,
    produto VARCHAR(100),
    ano INT,
    qtd_produzida_ton DECIMAL(18,2),
    area_colhida_ha DECIMAL(18,2),
    valor_producao_reais DECIMAL(18,2),
    produtividade_ton_ha DECIMAL(18,2),

    FOREIGN KEY (cod_municipio_ibge)
    REFERENCES dim_municipio(cod_municipio_ibge)
);