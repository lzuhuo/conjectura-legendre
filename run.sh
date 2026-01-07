#!/bin/bash
# run.sh - Orquestração completa da conjectura de Legendre (parametrizado)

set -e  # parar em caso de erro

# Pega o limite máximo de n da linha de comando (default = 10000)
MAXN=${1:-10000}

# Criar pasta de saída com timestamp
OUTDIR="results_$(date +%Y%m%d_%H%M%S)"
mkdir -p "$OUTDIR"

echo "=== Etapa 1: Gerando métricas básicas com Node.js ==="
node analyze_legendre.js $MAXN

echo "=== Etapa 2: Gerando gráficos básicos com Python ==="
python3 plot_metrics.py

# Mover resultados básicos
mv metrics.csv "$OUTDIR/"
mv plot_C_vs_n.png "$OUTDIR/"
mv plot_maxGap_vs_n.png "$OUTDIR/"
mv plot_density_compare.png "$OUTDIR/"
mv plot_residuals_histogram.png "$OUTDIR/"
mv residuals_summary.csv "$OUTDIR/"

echo "=== Etapa 3: Gerando métricas estendidas com Node.js ==="
node generate_metrics_extended.js $MAXN

echo "=== Etapa 4: Analisando métricas estendidas com Python ==="
python3 analyze_metrics.py

echo "=== Etapa 5: Testando presença de primos em janelas ==="
python3 window_presence_test.py

# Só agora mover os arquivos estendidos e avançados
mv legendre_intervals.csv "$OUTDIR/"
mv short_windows.csv "$OUTDIR/"
mv worst_cases.csv "$OUTDIR/"
mv variance_residuals_by_alpha.png "$OUTDIR/"
mv relative_error_density.png "$OUTDIR/"
mv variance_summary.csv "$OUTDIR/"
mv worst_legendre_cases.csv "$OUTDIR/"
mv window_failures.csv "$OUTDIR/"
# Mover histogramas por alpha
for f in hist_residuals_alpha_*png; do
  [ -e "$f" ] && mv "$f" "$OUTDIR/"
done

echo "=== Etapa 6: Compactando resultados em ZIP ==="
zip -r "${OUTDIR}.zip" "$OUTDIR"

echo "=== Processo concluído com sucesso! ==="
echo "Resultados salvos em: $OUTDIR"
echo "Arquivo compactado: ${OUTDIR}.zip"
