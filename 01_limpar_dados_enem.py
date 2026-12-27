import pandas as pd

print("Lendo microdados reais do ENEM de Alagoas (dados/Selec_AL.txt)...")

# Colunas oficiais do INEP que vamos usar na análise
colunas = [
    'NO_MUNICIPIO_RESIDENCIA',
    'TP_ESCOLA',
    'NU_NOTA_REDACAO',
    'NU_NOTA_MT',
    'NU_NOTA_LC',
    'NU_NOTA_CN',
    'NU_NOTA_CH',
    'Q006'  # Faixa de renda familiar no questionário socioeconômico do ENEM
]

# Ler o arquivo oficial separado por ';' (encoding latin1 é o padrão do INEP)
df = pd.read_csv('dados/Selec_AL.txt', sep=';', encoding='latin1', usecols=colunas)

print(f"Total de inscritos encontrados em Alagoas: {len(df)}")

# Limpeza: remover quem faltou às provas (notas nulas)
df_limpo = df.dropna(subset=['NU_NOTA_REDACAO', 'NU_NOTA_MT', 'NU_NOTA_LC', 'NU_NOTA_CN', 'NU_NOTA_CH']).copy()

# Traduzir o código de Tipo de Escola do dicionário oficial do INEP
mapa_escola = {
    1: 'Não Respondeu',
    2: 'Pública',
    3: 'Privada',
    4: 'Exterior'
}
df_limpo['tipo_escola'] = df_limpo['TP_ESCOLA'].map(mapa_escola)

# Renomear colunas para ficar limpo e fácil de consultar no SQL
df_limpo = df_limpo.rename(columns={
    'NO_MUNICIPIO_RESIDENCIA': 'municipio',
    'NU_NOTA_REDACAO': 'nota_redacao',
    'NU_NOTA_MT': 'nota_matematica',
    'NU_NOTA_LC': 'nota_linguagens',
    'NU_NOTA_CN': 'nota_natureza',
    'NU_NOTA_CH': 'nota_humanas',
    'Q006': 'faixa_renda'
})

# Selecionar apenas as colunas finais tratadas
df_final = df_limpo[['municipio', 'tipo_escola', 'faixa_renda', 'nota_redacao', 'nota_matematica', 'nota_linguagens', 'nota_natureza', 'nota_humanas']]

# Salvar base limpa pronta para o SQL
df_final.to_csv('dados/enem_alagoas_limpo.csv', index=False, encoding='utf-8')
print(f"Sucesso! {len(df_final)} candidatos presentes salvos em 'dados/enem_alagoas_limpo.csv'")
print(df_final.head(5))