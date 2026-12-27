# 📊 Análise Exploratória dos Microdados do ENEM — Alagoas

Projeto de **Engenharia e Análise de Dados** utilizando **Python** e **SQL** para investigar o desempenho dos estudantes de Alagoas no Exame Nacional do Ensino Médio (ENEM), com base nos microdados oficiais do INEP.

---

### 🎯 Objetivos do Projeto
1. **Extração e Limpeza (ETL):** Tratar os microdados brutos de Alagoas (91.707 inscritos), filtrando apenas os **68.750 candidatos presentes** nas 5 provas objetivas e na redação.
2. **Armazenamento e Consultas SQL:** Estruturar a base tratada em um banco de dados relacional (**SQLite**) e responder a perguntas de negócio utilizando consultas SQL (`GROUP BY`, `HAVING`, `AVG`, `ORDER BY`).
3. **Visualização de Dados:** Gerar gráficos claros para identificar disparidades educacionais por município, rede de ensino e faixa de renda familiar.

---

### 🛠️ Tecnologias Utilizadas
* **Linguagem:** `Python 3`
* **Manipulação de Dados:** `Pandas`
* **Banco de Dados & Consultas:** `SQL` (`SQLite3`)
* **Visualização:** `Matplotlib` & `Seaborn`

---

### 📈 Principais Resultados e Gráficos

#### 1. Top 10 Municípios de Alagoas na Redação
Análise dos municípios com pelo menos 100 candidatos presentes, ordenados pela maior nota média na redação:

![Top 10 Municípios na Redação](graficos/top10_municipios_redacao.png)

---

#### 2. Desempenho: Escola Pública vs. Escola Privada
Comparação das médias reais obtidas pelos estudantes das redes pública e privada nas 5 áreas avaliadas:

![Comparativo Escolas](graficos/comparativo_escolas_real.png)

---

#### 3. Impacto da Renda Familiar na Média Geral
Evolução da média geral das 5 provas de acordo com as faixas de renda familiar declaradas no questionário socioeconômico do INEP (`A` = Sem renda até `Q` = Acima de 20 salários mínimos):

![Impacto da Renda](graficos/impacto_renda_enem.png)

---

### 💡 Principais Conclusões
* **Taxa de Abstenção:** Dos 91.707 inscritos em Alagoas na base analisada, 68.750 realizaram todas as provas (cerca de **25% de abstenção**).
* **Desigualdade Socioeconômica:** Há uma correlação direta entre a faixa de renda familiar e o desempenho médio geral, saindo da faixa dos ~470 pontos nas menores faixas para mais de **620 pontos** nas faixas mais altas.
* **Diferença entre Redes:** A rede privada apresenta médias superiores em todas as áreas do conhecimento, com maior destaque em Matemática e Redação.

---

### 🚀 Como Executar o Projeto Localmente

1. Clone este repositório:
   ```bash
   git clone https://github.com
   ```
2. Instale as dependências:
   ```bash
   pip install pandas matplotlib seaborn
   ```
3. Baixe o arquivo de microdados de Alagoas (`Selec_AL.txt`), coloque dentro da pasta `dados/` e execute os scripts na ordem:
   ```bash
   python 01_limpar_dados_enem.py
   python 02_analise_sql_graficos.py
   ```