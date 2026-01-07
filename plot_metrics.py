# plot_metrics.py (versão revisada com filtro de valores não finitos)

import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')  # backend não interativo, mais rápido
import matplotlib.pyplot as plt

def load_csv(path):
    rows = []
    with open(path, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows

# Carregar dados
rows = load_csv('metrics.csv')

# Converter para arrays NumPy
n = np.array([int(r['n']) for r in rows])
C = np.array([float(r['C']) for r in rows])
primeCount = np.array([int(r['primeCount']) for r in rows])
intervalLen = np.array([int(r['intervalLen']) for r in rows])
realDensity = np.array([float(r['realDensity']) for r in rows])
heurDensity = np.array([float(r['heuristicDensity']) for r in rows])
maxGap = np.array([int(r['maxGap']) for r in rows])

# Estatísticas dos resíduos (filtrando valores não finitos)
residuals = realDensity - heurDensity
residuals = residuals[np.isfinite(residuals)]

if residuals.size > 0:
    mean_res = residuals.mean()
    var_res = residuals.var()
    sd_res = residuals.std()
else:
    mean_res, var_res, sd_res = 0.0, 0.0, 0.0

print("Resumo estatístico dos resíduos:")
print(f"  Média = {mean_res:.6f}")
print(f"  Variância = {var_res:.6f}")
print(f"  Desvio padrão = {sd_res:.6f}")

# Salvar resumo em CSV
with open('residuals_summary.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['mean','variance','stddev'])
    writer.writerow([mean_res, var_res, sd_res])

# Gráfico C vs n
plt.figure(figsize=(8,5))
plt.plot(n, C, lw=1.2)
plt.xlabel('n')
plt.ylabel('C(n)')
plt.title('Constante de Legendre C(n)')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('plot_C_vs_n.png', dpi=150)

# Gráfico maxGap vs n
plt.figure(figsize=(8,5))
plt.plot(n, maxGap, lw=1.2, color='darkorange')
plt.xlabel('n')
plt.ylabel('Maior lacuna de primos')
plt.title('Maior lacuna dentro do intervalo de Legendre')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('plot_maxGap_vs_n.png', dpi=150)

# Comparação densidade real vs heurística
plt.figure(figsize=(8,5))
plt.plot(n, realDensity, label='Densidade real', lw=1.2)
plt.plot(n, heurDensity, label='Densidade heurística', lw=1.2)
plt.xlabel('n')
plt.ylabel('densidade')
plt.title('Comparação densidade real vs heurística')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('plot_density_compare.png', dpi=150)

# Histograma dos resíduos (apenas se houver dados válidos)
if residuals.size > 0:
    plt.figure(figsize=(8,5))
    plt.hist(residuals, bins=50, color='steelblue', edgecolor='black')
    plt.xlabel('resíduo')
    plt.ylabel('frequência')
    plt.title('Histograma dos resíduos (densidade real - heurística)')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('plot_residuals_histogram.png', dpi=150)

print("Gráficos salvos: plot_C_vs_n.png, plot_maxGap_vs_n.png, plot_density_compare.png, plot_residuals_histogram.png")
