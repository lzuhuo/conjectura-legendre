# window_presence_test.py (versão otimizada para CSVs grandes)

import pandas as pd

# Carregar em chunks para não estourar memória
failures = []

for chunk in pd.read_csv('short_windows.csv', chunksize=50000):
    # Filtrar janelas com count == 0 (falha: nenhum primo encontrado)
    fails = chunk[chunk['count'] == 0]
    if not fails.empty:
        failures.append(fails)

if failures:
    failures_df = pd.concat(failures, ignore_index=True)
    failures_df.to_csv('window_failures.csv', index=False)
    print(f"Arquivo window_failures.csv gerado com {len(failures_df)} falhas.")
else:
    print("Nenhuma falha encontrada nas janelas.")
