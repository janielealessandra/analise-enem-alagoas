import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Ler a base real limpa com os 68.750 candidatos de Alagoas
df = pd.read_csv('dados/enem_alagoas_limpo.csv')

# 2. Criar e conectar ao banco de dados SQLite
conexao = sqlite3.connect('dados/enem_alagoas.db')
df.to_sql('resultados_enem', conexao, if_exists='replace', index=False)
print("Banco SQLite atualizado com 68.750 registros reais!\n")

# 3. Consulta SQL 1: Top 10 Municípios de Alagoas com maior média na Redação (com pelo menos 100 candidatos)
query_municipios = """
SELECT 
    municipio,
    COUNT(*) AS total_candidatos,
    ROUND(AVG(nota_redacao), 1) AS media_redacao,
    ROUND(AVG(nota_matematica), 1) AS media_matematica
FROM resultados_enem
GROUP BY municipio
HAVING COUNT(*) >= 100
ORDER BY media_redacao DESC
LIMIT 10;
"""
df_municipios = pd.read_sql_query(query_municipios, conexao)
print("--- Top 10 Municípios na Redação (SQL) ---")
print(df_municipios, "\n")

# 4. Consulta SQL 2: Comparação entre Escola Pública e Privada (ignorando 'Não Respondeu')
query_escolas = """
SELECT 
    tipo_escola,
    COUNT(*) AS total_alunos,
    ROUND(AVG(nota_redacao), 1) AS Redacao,
    ROUND(AVG(nota_matematica), 1) AS Matematica,
    ROUND(AVG(nota_linguagens), 1) AS Linguagens,
    ROUND(AVG(nota_natureza), 1) AS Natureza,
    ROUND(AVG(nota_humanas), 1) AS Humanas
FROM resultados_enem
WHERE tipo_escola IN ('Pública', 'Privada')
GROUP BY tipo_escola;
"""
df_escolas = pd.read_sql_query(query_escolas, conexao)
print("--- Média Real: Escola Pública vs. Privada (SQL) ---")
print(df_escolas, "\n")

# 5. Consulta SQL 3: Média Geral por Faixa de Renda Familiar (Q006 do INEP)
query_renda = """
SELECT 
    faixa_renda,
    COUNT(*) AS total_candidatos,
    ROUND(AVG((nota_redacao + nota_matematica + nota_linguagens + nota_natureza + nota_humanas) / 5.0), 1) AS media_geral
FROM resultados_enem
GROUP BY faixa_renda
ORDER BY faixa_renda ASC;
"""
df_renda = pd.read_sql_query(query_renda, conexao)
print("--- Média Geral por Faixa de Renda (SQL) ---")
print(df_renda, "\n")

conexao.close()

# Configurar estilo visual dos gráficos
sns.set_theme(style="whitegrid")

# Gráfico 1: Top 10 Municípios na Redação
plt.figure(figsize=(10, 5))
sns.barplot(data=df_municipios, x='media_redacao', y='municipio', hue='municipio', palette='viridis', legend=False)
plt.title('Top 10 Municípios de Alagoas com Maior Média na Redação (ENEM)', fontsize=13, fontweight='bold')
plt.xlabel('Nota Média na Redação')
plt.ylabel('Município')
plt.xlim(400, 750)
plt.tight_layout()
plt.savefig('graficos/top10_municipios_redacao.png', dpi=300)
plt.close()

# Gráfico 2: Comparativo Escola Pública vs Privada por Área
df_escolas_notas = df_escolas.drop(columns=['total_alunos']).melt(id_vars='tipo_escola', var_name='Area', value_name='Media')
plt.figure(figsize=(10, 5))
sns.barplot(data=df_escolas_notas, x='Area', y='Media', hue='tipo_escola', palette='Set2')
plt.title('Desempenho Real por Área: Escola Pública vs. Privada (Alagoas)', fontsize=13, fontweight='bold')
plt.xlabel('Área do Conhecimento')
plt.ylabel('Nota Média')
plt.ylim(350, 750)
plt.legend(title='Tipo de Escola')
plt.tight_layout()
plt.savefig('graficos/comparativo_escolas_real.png', dpi=300)
plt.close()

# Gráfico 3: Evolução da Média Geral conforme a Faixa de Renda (A = Nenhuma renda até Q = Mais de 20 salários)
plt.figure(figsize=(11, 5))
sns.lineplot(data=df_renda, x='faixa_renda', y='media_geral', marker='o', linewidth=2.5, color='#2b5c8f')
plt.title('Impacto da Renda Familiar na Média Geral do ENEM em Alagoas (Faixas A a Q)', fontsize=13, fontweight='bold')
plt.xlabel('Faixa de Renda Familiar (A = Sem renda → Q = Maior renda)')
plt.ylabel('Média Geral das 5 Provas')
plt.tight_layout()
plt.savefig('graficos/impacto_renda_enem.png', dpi=300)
plt.close()

print("3 gráficos reais salvos com sucesso na pasta 'graficos/'!")