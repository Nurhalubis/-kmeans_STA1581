# analisis.qmd Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans. Steps use checkbox (`- [ ]`) syntax.

**Goal:** One Quarto file `~/kmeans_STA1581/analisis.qmd` in R. It does EDA, k-means (log1p + scaling), elbow + silhouette, and explains each cluster in simple Bahasa Indonesia.

**Architecture:** One self-contained `.qmd`. Data is read from `~/testing_data_tugas_praktikum_STA1581.csv`. Numbers in the text come from inline R, so text and results always match.

**Tech Stack:** R, tidyverse (readr, dplyr, tidyr, ggplot2), cluster (`silhouette`), knitr (`kable`), Quarto → HTML.

## Global Constraints
- Packages: tidyverse, ggplot2, cluster, knitr only (all are installed).
- `set.seed(42)`, `kmeans(nstart = 25, iter.max = 100)`.
- Data: 5.000 rows, ID + X1–X11, no NA.
- log1p only for columns with skewness > 2: X1, X2, X3, X6, X8, X9 (checked: 4.40, 5.11, 4.18, 2.61, 5.57, 3.97). X4, X5, X7 are proportions (0–1), so no log. X10, X11 have skew under 2.
- Then `scale()` on all X1–X11. ID is not used.
- Text: Bahasa Indonesia, simple words, short sentences.

## Review Focus
- Zero values (X8, X9 are 0 in about 34% of rows): log1p must handle 0 → check no `-Inf`/NA after transform.
- Silhouette on 5.000 rows: `dist()` is about 12,5 juta pairs; this is OK in memory, but compute it once and reuse.
- k choice: elbow may have no clear bend → choose k by highest silhouette, and say so in text.
- Cluster labels change between runs → fixed seed; profile table uses original (not scaled) values.
- Interpretation must match real output → write it after the first render.

---

### Task 1: Write and render analisis.qmd

**Files:** Create `~/kmeans_STA1581/analisis.qmd`

Sections:
1. Setup: load packages, read CSV.
2. EDA: size, NA check, summary table, histograms (raw), skewness table, correlation heatmap.
3. Preprocessing: log1p on 6 columns, `scale()`, histograms after transform.
4. Pemilihan k: k = 2..10, table of WSS + mean silhouette, elbow plot, silhouette plot.
5. Model akhir: k = best silhouette, cluster size, PCA plot coloured by cluster.
6. Profil cluster: median and mean of original values per cluster, z-score heatmap.
7. Interpretasi tiap cluster (simple Bahasa Indonesia) + kesimpulan + batasan.

- [ ] **Step 1:** Write the file.
- [ ] **Step 2:** Run `quarto render analisis.qmd`. Expected: `analisis.html` made, no error.
- [ ] **Step 3:** Read the cluster profile output, then write the interpretation text to match it.
- [ ] **Step 4:** Render again. Expected: no error, text matches tables.
