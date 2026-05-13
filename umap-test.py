import umap
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

df = pd.read_csv(r'\umap\datatest.csv',header=None,sep=';')

X = df.values

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

model = umap.UMAP(n_neighbors=30,min_dist=0.4,random_state=42)

X_u = model.fit_transform(X_scaled)

kmeans = KMeans(n_clusters=4,random_state=42)

clusters = kmeans.fit_predict(X_scaled)

plt.scatter(X_u[:,0],X_u[:,1],marker='s',c=clusters,cmap='Accent')
plt.colorbar(label='Cluster')
plt.show()