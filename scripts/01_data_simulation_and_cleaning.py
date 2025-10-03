import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

# --- Passo 1: Simulação do Dataset ---
print("Iniciando a simulação do dataset de vendas...")

# Definindo os produtos e categorias para a simulação
produtos_lista = {
    'Eletrônicos': ['Smartphone', 'Notebook', 'Tablet', 'Smartwatch'],
    'Vestuário': ['Camiseta', 'Calça Jeans', 'Tênis', 'Jaqueta'],
    'Casa e Cozinha': ['Cafeteira', 'Liquidificador', 'Aspirador de Pó', 'Panela Elétrica']
}
categorias = list(produtos_lista.keys())

# Período dos dados conforme solicitado: 01/01/2023 a 31/12/2023
start_date = datetime(2023, 1, 1)
end_date = datetime(2023, 12, 31)

# Gerando 60 registros para garantir pelo menos 50 após a limpeza
num_records = 60
data = []

for i in range(num_records):
    categoria = random.choice(categorias)
    produto = random.choice(produtos_lista[categoria])
    data_venda = start_date + timedelta(days=random.randint(0, (end_date - start_date).days))
    
    # Preços base para cada produto
    precos = {
        'Smartphone': 1500, 'Notebook': 3500, 'Tablet': 1200, 'Smartwatch': 800,
        'Camiseta': 50, 'Calça Jeans': 120, 'Tênis': 250, 'Jaqueta': 300,
        'Cafeteira': 150, 'Liquidificador': 100, 'Aspirador de Pó': 400, 'Panela Elétrica': 200
    }
    
    preco_base = precos[produto]
    
    registro = {
        'ID': i + 1,
        'Data': data_venda.strftime('%Y-%m-%d'),
        'Produto': produto,
        'Categoria': categoria,
        'Quantidade': random.randint(1, 10),
        'Preco': round(random.uniform(preco_base * 0.9, preco_base * 1.1), 2)
    }
    data.append(registro)

df = pd.DataFrame(data)

# Introduzindo "sujeira" nos dados para a etapa de limpeza
# 1. Adicionar valores faltantes (NaN)
for _ in range(5):
    df.loc[random.randint(0, num_records-1), 'Quantidade'] = np.nan

# 2. Adicionar registros duplicados
duplicate_rows = df.sample(n=3)
df = pd.concat([df, duplicate_rows]).reset_index(drop=True)

# Criar pasta 'data' se não existir
if not os.path.exists('data'):
    os.makedirs('data')

# Salvar uma cópia do dataset "sujo" (raw) antes de qualquer limpeza
df.to_csv('data/data_raw.csv', index=False, date_format='%Y-%m-%d')
print("Dataset bruto (não limpo) salvo em 'data/data_raw.csv'.")
print(f"Dataset simulado com {len(df)} registros (incluindo duplicatas e valores faltantes).")

# --- Passo 2: Limpeza dos Dados ---
print("\nIniciando a limpeza dos dados...")

# 1. Conversão de tipos de dados
df['Data'] = pd.to_datetime(df['Data'])

# 2. Tratamento de valores faltantes 
# Optei por preencher os valores faltantes com a média para preservar os registros.
print(f"Registros antes de tratar valores faltantes: {len(df)}")
media_quantidade = df['Quantidade'].mean()

df['Quantidade'] = df['Quantidade'].fillna(media_quantidade)

# Arredondar e converter para inteiro, pois a quantidade deve ser um número inteiro.
df['Quantidade'] = df['Quantidade'].round().astype(int)
print(f"Registros após tratar valores faltantes: {len(df)}") # O número não deve mudar

# 3. Remoção de duplicatas
print(f"Registros antes de remover duplicatas: {len(df)}")
df.drop_duplicates(inplace=True)
print(f"Registros após remover duplicatas: {len(df)}")

# Reajustando o ID para ser único após a limpeza
df = df.reset_index(drop=True)
df['ID'] = df.index + 1

# --- Passo 3: Análise e Salvamento ---
print("\nRealizando análise inicial...")

# Calculando o total de vendas (Quantidade * Preço) por transação
df['Total_Vendas'] = df['Quantidade'] * df['Preco']

# Calculando o total de vendas por produto
vendas_por_produto = df.groupby('Produto')['Total_Vendas'].sum().sort_values(ascending=False)

# Identificando o produto com o maior número de vendas totais
produto_mais_vendido = vendas_por_produto.index[0]
total_produto_mais_vendido = vendas_por_produto.iloc[0]

print("\n--- Análise de Vendas ---")
print("Total de vendas por produto:")
print(vendas_por_produto)
print("\nProduto com maior volume de vendas:")
print(f"Produto: {produto_mais_vendido} | Total: R${total_produto_mais_vendido:,.2f}")

# Salvando o dataset limpo em um arquivo CSV
output_path = 'data/data_clean.csv'
df.to_csv(output_path, index=False, date_format='%Y-%m-%d')

print(f"\nDataset limpo e salvo com sucesso em '{output_path}'.")
print(f"O dataset final contém {len(df)} registros.")