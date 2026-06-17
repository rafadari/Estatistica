# Identificacao das colunas e analises planejadas

A aba principal da planilha e `Dados_Brutos`, com 220 registros e 22 colunas originais. A aba `Dicionario` foi usada para confirmar a descricao e a classificacao estatistica de cada variavel.

| Coluna | Tipo estatistico | Como sera analisada |
|---|---|---|
| `id_projeto` | Quantitativa discreta / identificador | Usada apenas para identificar registros. Nao entra em medias, correlacoes ou testes. |
| `ano_conclusao` | Qualitativa ordinal / temporal | Frequencia por ano e grafico de barras para caracterizar a distribuicao 2024/2025. |
| `setor_cliente` | Qualitativa nominal | Frequencias e grafico de barras para mostrar os setores atendidos. |
| `metodologia` | Qualitativa nominal | Frequencias, grafico de barras e comparacao de desempenho entre grupos. |
| `equipe` | Qualitativa nominal | Frequencias e grafico de barras para caracterizar o perfil das equipes. |
| `porte_projeto` | Qualitativa ordinal | Frequencias, grafico de barras, codificacao ordinal e relacao com `custo_real_mil`. |
| `complexidade` | Qualitativa ordinal | Frequencias, grafico de barras, codificacao ordinal, relacao com atraso e teste de hipotese. |
| `num_desenvolvedores` | Quantitativa discreta | Estatisticas descritivas quando necessario para perfil de equipe. |
| `experiencia_media_anos` | Quantitativa continua | Estatisticas descritivas, histograma, boxplot e correlacao com `bugs_total`. |
| `duracao_planejada_dias` | Quantitativa discreta | Estatisticas descritivas, histograma, boxplot e comparacao com duracao real. |
| `duracao_real_dias` | Quantitativa discreta | Estatisticas descritivas, histograma, boxplot e analise de desempenho de prazo. |
| `atraso_dias` | Quantitativa discreta | Estatisticas descritivas, histograma, boxplot, intervalo de confianca e testes com complexidade. |
| `mudancas_requisitos` | Quantitativa discreta | Estatisticas descritivas auxiliares e possivel interpretacao de impacto em retrabalho/atraso. |
| `horas_extras` | Quantitativa continua | Estatisticas descritivas, histograma, boxplot, relacao com `entregue_no_prazo` e teste de Welch. |
| `bugs_total` | Quantitativa discreta | Estatisticas descritivas, histograma, boxplot e correlacao com experiencia da equipe. |
| `bugs_criticos` | Quantitativa discreta | Estatisticas descritivas, histograma e boxplot como indicador de qualidade. |
| `tempo_medio_correcao_horas` | Quantitativa continua | Estatisticas descritivas para avaliar esforco de correcao de defeitos. |
| `retrabalho_horas` | Quantitativa continua | Estatisticas descritivas, histograma, boxplot e correlacao com satisfacao do cliente. |
| `custo_estimado_mil` | Quantitativa continua | Estatisticas descritivas, histograma, boxplot e comparacao com custo real. |
| `custo_real_mil` | Quantitativa continua | Estatisticas descritivas, histograma, boxplot e relacao com porte do projeto. |
| `satisfacao_cliente` | Quantitativa discreta / escala | Estatisticas descritivas, histograma, boxplot, intervalo de confianca e relacao com retrabalho. |
| `entregue_no_prazo` | Qualitativa nominal binaria | Frequencias, grafico de barras, proporcao com intervalo de confianca e relacao com horas extras. |

## Relacoes investigadas

- Experiencia da equipe x quantidade de defeitos: correlacao de Pearson e Spearman entre `experiencia_media_anos` e `bugs_total`, com grafico de dispersao.
- Complexidade x atraso: codificacao ordinal de `complexidade`, correlacao de Spearman com `atraso_dias`, boxplot e teste Mann-Whitney.
- Retrabalho x satisfacao do cliente: correlacoes de Pearson e Spearman entre `retrabalho_horas` e `satisfacao_cliente`, com dispersao.
- Horas extras x cumprimento de prazo: correlacao ponto-bisserial entre `horas_extras` e `entregue_no_prazo`, alem de teste t de Welch.
- Porte do projeto x custo final: codificacao ordinal de `porte_projeto`, correlacao de Spearman com `custo_real_mil` e boxplot.
- Metodologia x desempenho: criacao do `indice_desempenho`, combinando atraso, bugs, retrabalho, estouro de custo e satisfacao; comparacao entre metodologias por Kruskal-Wallis.

## Parametros para intervalos de confianca

- Media de `atraso_dias`: escolhida por representar cumprimento de prazo.
- Media de `satisfacao_cliente`: escolhida por representar percepcao final do cliente.
- Proporcao de `entregue_no_prazo`: incluida como indicador gerencial direto de confiabilidade de entrega.
