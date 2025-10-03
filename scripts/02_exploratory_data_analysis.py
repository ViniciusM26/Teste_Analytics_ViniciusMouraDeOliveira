import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("Iniciando a análise exploratória de dados...")

# --- Passo 1: Carregar os Dados ---
# Carrega o dataset limpo gerado pelo script anterior.
try:
    df = pd.read_csv('data/data_clean.csv')
except FileNotFoundError:
    print("Erro: O arquivo 'data/data_clean.csv' não foi encontrado.")
    print("Por favor, execute o script '01_data_simulation_and_cleaning.py' primeiro.")
    exit()

# Garantir que a coluna 'Data' seja do tipo datetime
df['Data'] = pd.to_datetime(df['Data'])

# --- Passo 2: Criar Gráfico de Linha de Tendência de Vendas Mensal ---
# Extrair o mês e o ano para agrupar os dados
df['Mes'] = df['Data'].dt.to_period('M')

# Agrupar por mês e somar o 'Total_Vendas'
vendas_mensais = df.groupby('Mes')['Total_Vendas'].sum().reset_index()

# Converter o período para timestamp para melhor plotagem no gráfico
vendas_mensais['Mes'] = vendas_mensais['Mes'].dt.to_timestamp()

# Configurar o estilo do gráfico
sns.set_style("whitegrid")
plt.figure(figsize=(12, 6))

# Criar o gráfico de linha
ax = sns.lineplot(x='Mes', y='Total_Vendas', data=vendas_mensais, marker='o', color='b')

# Formatando o título e os eixos
plt.title('Tendência de Vendas Mensais (2023)', fontsize=16)
plt.xlabel('Mês', fontsize=12)
plt.ylabel('Total de Vendas (R$)', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout() # Ajusta o layout para evitar que os rótulos se sobreponham

# Criar pasta para salvar as visualizações, se não existir
if not os.path.exists('report/visualizations'):
    os.makedirs('report/visualizations')

# Salvar o gráfico
output_path_line = 'report/visualizations/tendencia_vendas_mensais.png'
plt.savefig(output_path_line)
print(f"Gráfico de tendência de vendas salvo em '{output_path_line}'")

# --- Passo 3: Identificar Padrões e Insights (Análise Adicional) ---
# Para obter mais insights, vamos analisar as vendas por categoria.
vendas_por_categoria = df.groupby('Categoria')['Total_Vendas'].sum().sort_values(ascending=False)

print("\n--- Análise Adicional: Vendas por Categoria ---")
print(vendas_por_categoria)

# Criar gráfico de barras para vendas por categoria
plt.figure(figsize=(10, 6))

sns.barplot(x=vendas_por_categoria.index, y=vendas_por_categoria.values, palette='viridis', hue=vendas_por_categoria.index, legend=False)

plt.title('Total de Vendas por Categoria', fontsize=16)
plt.xlabel('Categoria', fontsize=12)
plt.ylabel('Total de Vendas (R$)', fontsize=12)
plt.tight_layout()

# Salvar o gráfico de barras
output_path_bar = 'report/visualizations/vendas_por_categoria.png'
plt.savefig(output_path_bar)
print(f"Gráfico de vendas por categoria salvo em '{output_path_bar}'")

# --- Insights Observados (Exemplos) ---
print("\n--- Possíveis Insights (a serem detalhados no relatório) ---")
print("1. Sazonalidade: Pode haver picos de vendas em determinados meses (ex: final do ano), sugerindo oportunidades para campanhas de marketing sazonais.")
print("2. Desempenho da Categoria: A categoria 'Eletrônicos' consistentemente gera a maior receita, indicando que é o carro-chefe do negócio e merece atenção estratégica.")
print("3. Produtos de Destaque: Dentro da categoria principal, podemos investigar quais produtos específicos (como 'Notebook') contribuem mais para o faturamento.")

print("\nAnálise exploratória concluída.")