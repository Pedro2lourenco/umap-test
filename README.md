# Análise de Dados com UMAP e K-Means

Este projeto realiza a geração, padronização, redução de dimensionalidade e agrupamento de dados utilizando técnicas de aprendizado de máquina não supervisionado.

## Objetivo

O objetivo é visualizar padrões e agrupamentos em um conjunto de dados sintéticos utilizando:

* Geração aleatória de dados numéricos;
* Padronização dos atributos;
* Redução de dimensionalidade com UMAP;
* Clusterização com K-Means;
* Visualização gráfica dos clusters encontrados.

## Estrutura do Projeto

* `gerador de dados`
  Responsável pela criação de um conjunto de dados sintético contendo 200 amostras e 30 atributos inteiros aleatórios.

* `código principal`
  Realiza:

  * leitura do arquivo CSV;
  * normalização dos dados;
  * aplicação do UMAP;
  * agrupamento com K-Means;
  * geração do gráfico bidimensional dos clusters.

## Tecnologias Utilizadas

* Python
* NumPy
* Pandas
* Matplotlib
* Scikit-learn
* UMAP-learn

## Etapas do Processamento

1. Geração de dados aleatórios.
2. Salvamento dos dados em arquivo CSV.
3. Leitura e preparação dos dados.
4. Padronização utilizando `StandardScaler`.
5. Redução de dimensionalidade com UMAP.
6. Clusterização com K-Means.
7. Visualização dos agrupamentos em gráfico 2D.

## Saída Esperada

O programa gera uma visualização bidimensional onde cada ponto representa uma amostra do conjunto de dados, colorida de acordo com o cluster identificado pelo algoritmo K-Means.

## Possíveis Aplicações

* Análise exploratória de dados;
* Visualização de padrões ocultos;
* Segmentação de grupos;
* Estudos introdutórios de aprendizado não supervisionado;
* Identificação de similaridades entre amostras.
