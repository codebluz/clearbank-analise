# Análise Financeira da ClearBank

Projeto desenvolvido para analisar um arquivo CSV com transações financeiras. O notebook valida e limpa os registros, calcula métricas mensais, identifica transações suspeitas e exporta os resultados.

## Arquivos do projeto

- `desafio-final.ipynb`: notebook principal com a análise completa.
- `transacoes.csv`: base de testes com registros válidos e inválidos.
- `relatorio.json`: relatório gerado pelo notebook.
- `grafico.png`: gráfico com o saldo de cada mês.
- `analise_pandas.py`: versão alternativa do agrupamento usando pandas.

## Como executar

### Google Colab

1. Abra o arquivo `desafio-final.ipynb` no Google Colab.
2. Envie `transacoes.csv` e `analise_pandas.py` para a mesma pasta do notebook.
3. No menu, escolha **Ambiente de execução > Executar tudo**.
4. Confira o relatório exibido e os arquivos `relatorio.json` e `grafico.png`.

### Jupyter Notebook local

1. Instale o Python 3.10 ou superior.
2. Instale as dependências opcionais com `pip install -r requirements.txt`.
3. Inicie o Jupyter com `jupyter notebook`.
4. Abra `desafio-final.ipynb` e execute todas as células em ordem.

Também é possível executar a análise opcional no terminal:

```bash
python analise_pandas.py
```

## Resultados gerados

Ao final da execução, o notebook apresenta a quantidade de linhas válidas e inválidas, o período analisado, as métricas de cada mês e as transações acima de R$ 10.000,00. O mesmo resumo é salvo em `relatorio.json`, e o saldo mensal é apresentado em `grafico.png`.
