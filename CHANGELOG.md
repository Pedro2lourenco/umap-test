# Changelog

Todas as mudanças notáveis neste projeto serão documentadas neste arquivo.

O formato baseia-se em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/),
e este projeto adere ao [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [1.0.0] - 2026-05-13

### Adicionado
- Script para geração de dados de teste sintéticos utilizando `numpy` (matriz 200x30).
- Integração do `StandardScaler` do scikit-learn para normalização de dados.
- Implementação de redução de dimensionalidade utilizando `UMAP` (n_neighbors=30, min_dist=0.4).
- Implementação do algoritmo de clusterização `K-Means` com 4 clusters pré-definidos.
- Visualização de dados bidimensional com `matplotlib`, mapeando as cores dos pontos aos clusters identificados pelo K-Means.
- Arquivos de documentação base: `README.md`, `CHANGELOG.md` e `LICENSE`.