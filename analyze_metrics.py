# analyze_metrics.py (versão revisada com NumPy e sem coluna 'C')

import csv
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')  # backend não interativo
import matplotlib.pyplot as plt
from collections import defaultdict

def load_csv(path):
    rows = []
    with open(path, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows

# Carregar dados
legendre = load_csv('legendre_intervals.csv')
windows = load_csv('short_windows.csv')

# Converter para arrays NumPy
n_vals = np.array([int(r['n']) for r in legendre])
primeCounts = np.array([int(r['primeCount']) for r in legendre])
intervalLens = np.array([int(r['intervalLen']) for r in legendre])
realDensity = np.array([float(r['realDensity']) for r in legendre])
heurCount = np.array([float(r['heuristicCountLegendre']) for r in legendre])

# Erro relativo densidade vs heurística
heurDensity = heurCount / intervalLens
mask = np.isfinite(realDensity) & np.isfinite(heurDensity)
err_rel = np.abs(realDensity[mask] - heurDensity[mask]) / (realDensity[mask] + 1e-12)

# Variância dos resíduos por alpha e lado
group_residuals = defaultdict(list)
for r in windows:
    alpha = float(r['alpha'])
    side = r['side']
    residual = float(r['residual'])
    if math.isfinite(residual):
        group_residuals[(alpha, side)].append(residual)

variance_summary = []
for (alpha, side), vals in group_residuals.items():
    arr = np.array(vals)
    mu = arr.mean() if arr.size > 0 else 0.0
    sd = arr.std() if arr.size > 0 else 0.0
    variance_summary.append({'alpha': alpha, 'side': side,
                             'mean_residual': mu, 'sd_residual': sd})

# Piores casos: intervalos com menos primos
worst = sorted(legendre, key=lambda r: int(r['primeCount']))[:20]

# Gráfico variância por alpha
alphas = sorted(set(float(r['alpha']) for r in windows))
var_right, var_left = [], []
for a in alphas:
    vals_r = [float(r['residual']) for r in windows if float(r['alpha']) == a and r['side'] == 'right']
    vals_l = [float(r['residual']) for r in windows if float(r['alpha']) == a and r['side'] == 'left']
    arr_r = np.array([v for v in vals_r if math.isfinite(v)])
    arr_l = np.array([v for v in vals_l if math.isfinite(v)])
    var_right.append(arr_r.var() if arr_r.size > 0 else 0.0)
    var_left.append(arr_l.var() if arr_l.size > 0 else 0.0)

plt.figure(figsize=(8,5))
plt.plot(alphas, var_right, marker='o', label='Variância residual (right)')
plt.plot(alphas, var_left, marker='s', label='Variância residual (left)')
plt.xlabel('alpha')
plt.ylabel('variância dos resíduos')
plt.title('Variância dos resíduos por tamanho de janela')
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig('variance_residuals_by_alpha.png', dpi=150)

# Gráfico erro relativo ao longo de n
if err_rel.size > 0:
    plt.figure(figsize=(8,5))
    plt.plot(n_vals[mask], err_rel, lw=1.2)
    plt.xlabel('n')
    plt.ylabel('erro relativo')
    plt.title('Erro relativo: densidade real vs heurística reescalada')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('relative_error_density.png', dpi=150)

# Histogramas dos resíduos por alpha
for a in alphas:
    vals_r = [float(r['residual']) for r in windows if float(r['alpha']) == a and r['side'] == 'right']
    vals_l = [float(r['residual']) for r in windows if float(r['alpha']) == a and r['side'] == 'left']
    arr_r = np.array([v for v in vals_r if math.isfinite(v)])
    arr_l = np.array([v for v in vals_l if math.isfinite(v)])
    if arr_r.size > 0:
        plt.figure(figsize=(8,5))
        plt.hist(arr_r, bins=50, color='lightcoral', edgecolor='black')
        plt.title(f'Histograma dos resíduos (right) para alpha={a}')
        plt.xlabel('resíduo')
        plt.ylabel('frequência')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f'hist_residuals_alpha_{a}_right.png', dpi=150)
    if arr_l.size > 0:
        plt.figure(figsize=(8,5))
        plt.hist(arr_l, bins=50, color='lightblue', edgecolor='black')
        plt.title(f'Histograma dos resíduos (left) para alpha={a}')
        plt.xlabel('resíduo')
        plt.ylabel('frequência')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f'hist_residuals_alpha_{a}_left.png', dpi=150)

# Salvar sumários
with open('variance_summary.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['alpha','side','mean_residual','sd_residual'])
    w.writeheader()
    for row in variance_summary:
        w.writerow(row)

with open('worst_legendre_cases.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['n','primeCount','intervalLen','realDensity','heuristicCountLegendre'])
    w.writeheader()
    for r in worst:
        w.writerow({
            'n': r['n'],
            'primeCount': r['primeCount'],
            'intervalLen': r['intervalLen'],
            'realDensity': r['realDensity'],
            'heuristicCountLegendre': r['heuristicCountLegendre']
        })

print('Arquivos gerados: variance_residuals_by_alpha.png, relative_error_density.png, histogramas por alpha, variance_summary.csv, worst_legendre_cases.csv')
