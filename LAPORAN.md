# Laporan K-means Clustering: testing_data_tugas_praktikum_STA1581.csv

Data: 5.000 baris, variabel X1 sampai X11. Kode: `kmeans_clustering.py`.

## Preprocessing
1. `log1p` untuk X1, X2, X3, X8, X9. Kolom ini sangat miring ke kanan.
2. `StandardScaler` untuk X1 sampai X11 setelah `log1p`.

## Pemilihan k (grafik: `output/pemilihan_k.png`)

| k | Inertia | Silhouette |
|---|---|---|
| **2** | 41.997,9 | **0,2375** |
| 3 | 34.963,0 | 0,2349 |
| 4 | 29.916,6 | 0,2208 |
| 5 | 26.769,6 | 0,1963 |
| 6 | 25.067,2 | 0,1929 |
| 7 | 23.552,5 | 0,1977 |
| 8 | 22.310,6 | 0,1727 |

- **k optimal = 2**, karena silhouette score-nya paling tinggi.
- Grafik elbow tidak punya "siku" yang jelas. Inertia turun secara halus.
- Silhouette untuk k = 3 hampir sama (0,2349). Jadi k = 3 juga bisa dipakai sebagai alternatif.
- Silhouette sekitar 0,24 berarti **struktur cluster lemah**. Cluster-nya ada, tetapi batasnya tidak tajam.

## Profil cluster (rata-rata nilai asli, k = 2, random_state = 42)

| | Cluster 1 | Cluster 2 | Semua data |
|---|---|---|---|
| Jumlah anggota | 1.853 (37,1%) | 3.147 (62,9%) | 5.000 |
| % baris X8 = X9 = 0 | 2,6% | 52,6% | 34,1% |
| X1 | 24,53 | 160,77 | 110,28 |
| X2 | 12.763,41 | 37.188,68 | 28.136,67 |
| X3 | 11,12 | 59,19 | 41,38 |
| X4 | 0,703 | 0,750 | 0,733 |
| X5 | 0,771 | 0,938 | 0,876 |
| X6 | 3.913,14 | 8.406,00 | 6.740,94 |
| X7 | 0,677 | 0,820 | 0,767 |
| X8 | 1.828,31 | 398,58 | 928,44 |
| X9 | 32.157,49 | 6.285,47 | 15.873,64 |
| X10 | 4,19 | 8,95 | 7,19 |
| X11 | 2,49 | 4,33 | 3,65 |

**Interpretasi:**
- **Cluster 1 (kelompok "kecil, X8/X9 aktif"):** nilai X1, X2, X3, X6, X10, dan X11 rendah, tetapi X8 dan X9 tinggi, dan hampir semua baris punya X8/X9 lebih dari 0.
- **Cluster 2 (kelompok "besar, X8/X9 rendah"):** nilai X1, X2, X3, X6, X10, X11, serta rasio X5 dan X7 tinggi, dan lebih dari setengah barisnya punya X8 = X9 = 0.

## PCA 2D (grafik: `output/pca_clusters.png`)
- PC1 menjelaskan 39,3% variance dan PC2 menjelaskan 14,8% variance (total 54,1%).
- PC1 positif berarti X1, X2, X3 tinggi. PC1 negatif berarti X8, X9 tinggi. Dua cluster terpisah terutama di sepanjang PC1.
- Baris X8 = X9 = 0 (segitiga, 1.704 baris) hampir semuanya masuk Cluster 2 (1.656 baris).
- Ada kelompok kecil di kiri (PC1 sekitar −8). Ini kemungkinan 248 baris dengan X1 dan X3 hampir 0. Semuanya masuk Cluster 1.

## File output (`output/`)
- `pemilihan_k.png`, `pemilihan_k.csv`: elbow dan silhouette
- `profil_cluster.csv`: profil tiap cluster
- `hasil_cluster.csv`: data asli dengan kolom `cluster`
- `pca_clusters.png`, `pca_loadings.csv`: visualisasi dan loading PCA
