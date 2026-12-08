"""K-means clustering untuk testing_data_tugas_praktikum_STA1581.csv.

Langkah:
1. log1p untuk X1, X2, X3, X8, X9 (right-skewed)
2. StandardScaler untuk X1..X11 (setelah log1p)
3. Cari k optimal (2..8) dengan elbow (inertia) dan silhouette score
4. K-means dengan k optimal, random_state=42
5. Profil cluster: jumlah anggota dan rata-rata nilai ASLI X1..X11
6. Visualisasi PCA 2D dengan warna cluster; kelompok X8 = X9 = 0 ditandai

Jalankan:  .venv/bin/python kmeans_clustering.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

DATA = Path.home() / "testing_data_tugas_praktikum_STA1581.csv"
OUT = Path(__file__).resolve().parent / "output"
OUT.mkdir(exist_ok=True)

FEATURES = [f"X{i}" for i in range(1, 12)]
LOG_COLS = ["X1", "X2", "X3", "X8", "X9"]
K_RANGE = range(2, 9)
SEED = 42

# Palet kategorikal (urutan tetap) dan warna teks
SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600",
          "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"

plt.rcParams.update({
    "font.size": 10, "axes.edgecolor": TEXT2, "axes.labelcolor": TEXT,
    "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
    "grid.linewidth": 0.8, "axes.axisbelow": True, "text.color": TEXT,
})

# ---------------------------------------------------------------- data
df = pd.read_csv(DATA)
X_raw = df[FEATURES].copy()

# 1) log1p
X_log = X_raw.copy()
X_log[LOG_COLS] = np.log1p(X_log[LOG_COLS])

# 2) StandardScaler
X_scaled = StandardScaler().fit_transform(X_log)

# 3) cari k optimal
rows = []
for k in K_RANGE:
    km = KMeans(n_clusters=k, random_state=SEED, n_init=10).fit(X_scaled)
    rows.append({"k": k, "inertia": km.inertia_,
                 "silhouette": silhouette_score(X_scaled, km.labels_)})
k_table = pd.DataFrame(rows)
k_table.to_csv(OUT / "pemilihan_k.csv", index=False)
best_k = int(k_table.loc[k_table.silhouette.idxmax(), "k"])
print(k_table.round(4).to_string(index=False))
print(f"\nk optimal (silhouette tertinggi): {best_k}")

fig, axes = plt.subplots(1, 2, figsize=(11, 4))
for ax, col, title, ylab in [
    (axes[0], "inertia", "Elbow method", "Inertia (WCSS)"),
    (axes[1], "silhouette", "Silhouette score", "Silhouette score"),
]:
    ax.plot(k_table.k, k_table[col], color=SERIES[0], linewidth=2,
            marker="o", markersize=8, markeredgecolor="white", markeredgewidth=2)
    best = k_table.loc[k_table.k == best_k, col].item()
    ax.plot(best_k, best, marker="o", markersize=13, markerfacecolor="none",
            markeredgecolor=TEXT, markeredgewidth=1.5)
    ax.annotate(f"k = {best_k}", (best_k, best), textcoords="offset points",
                xytext=(12, -14), color=TEXT)
    ax.set_title(title, loc="left", fontweight="bold")
    ax.set_xlabel("Jumlah cluster (k)")
    ax.set_ylabel(ylab)
    ax.set_xticks(list(K_RANGE))
fig.tight_layout()
fig.savefig(OUT / "pemilihan_k.png", dpi=150)
plt.close(fig)

# 4) k-means final
km = KMeans(n_clusters=best_k, random_state=SEED, n_init=10).fit(X_scaled)
labels = km.labels_ + 1  # cluster mulai dari 1
df_out = df.assign(cluster=labels)
df_out.to_csv(OUT / "hasil_cluster.csv", index=False)

# 5) profil cluster (nilai asli)
zero_grp = (df.X8 == 0) & (df.X9 == 0)
profile = X_raw.groupby(labels).mean()
profile.insert(0, "n", pd.Series(labels).value_counts().sort_index())
profile.insert(1, "persen", (profile.n / len(df) * 100).round(1))
profile.insert(2, "persen_X8_X9_nol",
               zero_grp.groupby(labels).mean().mul(100).round(1))
profile.index.name = "cluster"
overall = X_raw.mean().to_frame("semua").T
profile.to_csv(OUT / "profil_cluster.csv")
print("\nProfil cluster (rata-rata nilai asli):")
print(profile.round(3).to_string())
print("\nRata-rata semua data:")
print(overall.round(3).to_string())
print("\nMedian per cluster:")
print(X_raw.groupby(labels).median().round(3).to_string())

# 6) PCA 2D
pca = PCA(n_components=2, random_state=SEED)
pc = pca.fit_transform(X_scaled)
ev = pca.explained_variance_ratio_ * 100
pd.DataFrame(pca.components_.T, index=FEATURES, columns=["PC1", "PC2"]) \
    .round(3).to_csv(OUT / "pca_loadings.csv")

fig, ax = plt.subplots(figsize=(9, 7))
for c in range(1, best_k + 1):
    color = SERIES[c - 1]
    m = labels == c
    ax.scatter(pc[m & ~zero_grp, 0], pc[m & ~zero_grp, 1], s=12, color=color,
               alpha=0.55, linewidths=0, label=f"Cluster {c} (n = {m.sum()})")
    ax.scatter(pc[m & zero_grp, 0], pc[m & zero_grp, 1], s=22, marker="^",
               facecolors="none", edgecolors=color, linewidths=0.8, alpha=0.8)
ax.scatter([], [], s=30, marker="^", facecolors="none", edgecolors=TEXT,
           label=f"Segitiga = X8 = X9 = 0 (n = {zero_grp.sum()})")
ax.set_title("K-means clusters pada PCA 2D", loc="left", fontweight="bold")
ax.set_xlabel(f"PC1 ({ev[0]:.1f}% variance)")
ax.set_ylabel(f"PC2 ({ev[1]:.1f}% variance)")
ax.legend(frameon=False, loc="best", markerscale=1.6)
fig.tight_layout()
fig.savefig(OUT / "pca_clusters.png", dpi=150)
plt.close(fig)
print(f"\nPCA explained variance: PC1 {ev[0]:.1f}%, PC2 {ev[1]:.1f}%")
print(pd.read_csv(OUT / "pca_loadings.csv", index_col=0).to_string())
print(f"\nOutput disimpan di: {OUT}")
