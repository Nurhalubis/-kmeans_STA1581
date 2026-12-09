# K-Means Clustering - STA1581

Analisis clustering untuk mata kuliah STA1581.
Tujuan: mengelompokkan observasi berdasarkan 11 variabel (X1-X11) dan memprofilkan tiap cluster.

## Alur kerja

kmeans_clustering.py -> output/*.csv + output/*.png -> analisis.qmd -> analisis.html

1. kmeans_clustering.py - Script utama
   - Log-transform fitur yang skewed
   - Scaling X1-X11
   - Pilih k pakai silhouette + elbow
   - Fit KMeans final
   - Profil cluster di nilai asli + proyeksi PCA

2. output/ - Hasil dari script
   - hasil_cluster.csv - Hasil cluster tiap observasi
   - pemilihan_k.csv + pemilihan_k.png - Bukti pemilihan k
   - profil_cluster.csv - Profil tiap cluster
   - pca_clusters.png + pca_loadings.csv - Hasil PCA

3. analisis.qmd - Laporan utama (sumber kebenaran)
   - Semua angka dan kesimpulan di laporan ini diambil dari file di output/
   - Jangan edit angka di laporan tanpa edit script + re-run

4. analisis.html - Hasil render dari analisis.qmd
   - Ini yang dibuka / dibagikan ke dosen

## Cara jalanin ulang

python kmeans_clustering.py

Terus render laporan:
quarto render analisis.qmd

## Struktur folder

kmeans_STA1581/
  README.md
  kmeans_clustering.py
  analisis.qmd
  analisis.html
  output/
  LAPORAN.md

## Catatan

- figure/ dan keyswitch/ tidak masuk commit utama, itu file tes / gambar pendukung.
- Jangan edit file di output/ manual, selalu re-run script.