
-- ====================================================================================
-- Consulta 1: Vendas Totais por Produto
-- Tarefa: Listar o nome do produto, categoria e a soma total de vendas
-- (Quantidade * Preço) para cada produto. Ordene o resultado pelo valor
-- total de vendas em ordem decrescente. 
-- ====================================================================================

"""
-- Lógica da Consulta:
-- 1. SELECT Produto, Categoria, SUM(Quantidade * Preco) AS TotalVendas: Seleciona as colunas
--    de agrupamento e calcula a soma do faturamento (Quantidade * Preco) para cada grupo.
--    A coluna calculada é renomeada para 'TotalVendas' para clareza.
-- 2. FROM vendas: Especifica que os dados vêm de uma tabela hipotética chamada 'vendas'
--    (que seria a representação do nosso arquivo data_clean.csv em um banco de dados).
-- 3. GROUP BY Produto, Categoria: Agrupa todas as linhas que compartilham o mesmo produto
--    e categoria, permitindo que a função SUM calcule o total para cada um deles.
-- 4. ORDER BY TotalVendas DESC: Organiza o resultado final do maior para o menor valor de
--    vendas, colocando os produtos mais vendidos no topo. 
"""

SELECT
    Produto,
    Categoria,
    SUM(Quantidade * Preco) AS TotalVendas
FROM
    vendas -- Nome hipotético da tabela baseada em data_clean.csv
GROUP BY
    Produto,
    Categoria
ORDER BY
    TotalVendas DESC;

-- ====================================================================================
-- Consulta 2: Produtos com Menores Vendas em Junho
-- Tarefa: Identificar os produtos que venderam menos no mês de junho de 2024. 
-- ====================================================================================
"""
-- Premissa e Lógica da Consulta:
-- O enunciado pede dados de junho de 2024, porém o dataset simulado abrange apenas
-- o período de 01/01/2023 a 31/12/2023. 
-- Portanto, a consulta foi adaptada para analisar junho de 2023, conforme os dados
-- disponíveis. Esta adaptação é uma premissa importante a ser documentada no README.md.

-- 1. SELECT Produto, SUM(Quantidade * Preco) AS TotalVendasJunho: Seleciona o produto
--    e calcula o seu faturamento total para o período filtrado.
-- 2. FROM vendas: Especifica a tabela de origem dos dados.
-- 3. WHERE STRFTIME('%Y-%m', Data) = '2023-06': Filtra os registros para incluir apenas
--    aqueles cuja data corresponde ao ano e mês de junho de 2023. A função STRFTIME
--    é comum em SQLite; outras funções como DATE_FORMAT() (MySQL) ou EXTRACT()
--    (PostgreSQL) poderiam ser usadas em outros sistemas de banco de dados.
-- 4. GROUP BY Produto: Agrupa os resultados por produto.
-- 5. ORDER BY TotalVendasJunho ASC: Organiza os resultados do menor para o maior valor
--    de vendas, garantindo que os produtos com o menor desempenho no mês apareçam primeiro.
"""
SELECT
    Produto,
    SUM(Quantidade * Preco) AS TotalVendasJunho
FROM
    vendas
WHERE
    STRFTIME('%Y-%m', Data) = '2023-06' -- Adaptado para o período de dados disponível
GROUP BY
    Produto
ORDER BY
    TotalVendasJunho ASC;