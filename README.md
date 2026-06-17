# Trabalho Final de Estatistica

Projeto em Python 3 para analisar a base de projetos da empresa ficticia SoftTech Analytics.

## Estrutura

- `data/`: planilha Excel usada na analise.
- `src/main.py`: ponto de entrada do programa.
- `src/config.py`: caminhos, parametros estatisticos e listas de variaveis.
- `src/data_loader.py`: localizacao, leitura e preparacao da planilha.
- `src/analysis.py`: estatisticas descritivas, correlacoes, intervalos e testes.
- `src/plots.py`: geracao dos graficos PNG.
- `src/report.py`: geracao do resumo em TXT.
- `graficos/`: imagens PNG geradas automaticamente.
- `resultados/`: resumo estatistico em TXT gerado automaticamente.
- `requirements.txt`: bibliotecas necessarias.

## Instalacao

No terminal da IntelliJ IDEA, dentro da pasta do projeto, execute:

```bash
python -m pip install -r requirements.txt
```

## Execucao na IntelliJ IDEA

1. Abra esta pasta como projeto na IntelliJ IDEA.
2. Configure um interpretador Python 3.
3. Instale as dependencias pelo terminal integrado usando o comando acima.
4. Abra `src/main.py`.
5. Clique com o botao direito no arquivo e escolha `Run 'main'`.

O programa le automaticamente a planilha `data/Dados_Brutos_estatistica_estudo_caso.xlsx`, cria a pasta `graficos` caso ela nao exista e salva o resumo em `resultados/resumo_resultados.txt`.

## Saidas Geradas

- Estatisticas descritivas das variaveis numericas.
- Frequencias das variaveis categoricas.
- Histogramas, boxplots, barras, dispersoes e heatmap de correlacao.
- Coeficientes de correlacao para relacoes relevantes.
- Intervalos de confianca de 95%.
- Testes de hipoteses com H0, H1, estatistica, p-valor, decisao e interpretacao.
- Conclusoes automaticas para apoiar o relatorio tecnico.
