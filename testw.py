import numpy as np

dados = np.random.randint(1, 6, size=(200,30))

np.savetxt(
    r'\umap\datatest.csv',
    dados,
    delimiter=';',
    fmt='%d'
)
