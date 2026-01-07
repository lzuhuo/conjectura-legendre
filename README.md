# Conjectura de Legendre — Experimentos Computacionais

![Node.js](https://img.shields.io/badge/Node.js-%E2%89%A518-green)
![Python](https://img.shields.io/badge/Python-%E2%89%A53.8-blue)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

Investigação **empírica e estatística** da **Conjectura de Legendre**, que afirma existir **ao menos um número primo** entre (n^2) e ((n+1)^2) para todo inteiro (n \ge 1).

> ⚠️ **Aviso**: este projeto **não prova** a conjectura. Ele fornece **evidências computacionais**, métricas e visualizações para análise exploratória.

---

## 📑 Sumário

* [Objetivo](#-objetivo)
* [Metodologia](#-metodologia)
* [Tecnologias](#️-tecnologias)
* [Requisitos](#️-requisitos)
* [Instalação](#-instalação)
* [Como Executar](#️-como-executar)
* [Saídas Geradas](#-saídas-geradas)
* [Otimização de Memória](#-otimização-de-memória)
* [Reprodutibilidade](#-reprodutibilidade)
* [Considerações](#-considerações)

---

## 🎯 Objetivo

Avaliar computacionalmente a Conjectura de Legendre por meio de simulações de larga escala, buscando:

* Quantificar a **distribuição de primos** nos intervalos ([n^2, (n+1)^2]);
* Comparar **densidades empíricas** com heurísticas clássicas (ex.: (1/\ln(x)));
* Medir **lacunas máximas**, variâncias e resíduos;
* Detectar **padrões, outliers e piores casos**;
* Gerar **gráficos e relatórios** para análise estatística.

---

## 🔬 Metodologia

1. **Definição dos intervalos**: ([n^2, (n+1)^2]).
2. **Geração de primos**:

   * *Segmented sieve adaptativo* para evitar alto consumo de memória.
3. **Coleta de métricas**:

   * Quantidade de primos por intervalo;
   * Constante empírica (C(n));
   * Densidade real vs. heurística;
   * Resíduos e variâncias em janelas curtas.
4. **Análise estatística**:

   * Identificação de *worst cases*;
   * Testes de presença/ausência de primos em sub-janelas.
5. **Visualização**:

   * Gráficos de evolução, histogramas e dispersões.

---

## 🛠️ Tecnologias

### Linguagens e Scripts

* **Node.js**

  * `analyze_legendre.js`
  * `generate_metrics_extended.js`
* **Python 3**

  * `analyze_metrics.py`
  * `plot_metrics.py`
  * `window_presence_test.py`
* **Bash**

  * `run.sh` (orquestração do pipeline)

### Bibliotecas Científicas

* `numpy` — cálculos numéricos
* `matplotlib` — geração de gráficos
* `csv` (nativo do Python)
* `pandas` (opcional)

---

## ⚙️ Requisitos

### Sistema

* Linux (testado em Ubuntu/Debian)
* **Node.js ≥ 18**
* **Python ≥ 3.8**

### Dependências Python

Instalação mínima:

```bash
sudo apt update
sudo apt install python3-numpy python3-matplotlib
```

Opcional (para análises adicionais):

```bash
sudo apt install python3-pandas
```

> ℹ️ O script `window_presence_test.py` funciona apenas com o módulo `csv`, sem dependências externas.

---

## 🚀 Otimização de Memória

O projeto foi projetado para escalar até valores grandes de (n) (ex.: 50.000 ou 100.000):

* **Segmented sieve adaptativo**

  * Processa ([n^2, (n+1)^2]) em blocos menores.
* **Controle dinâmico de memória**

  * Monitoramento via `process.memoryUsage()`.
  * Redução automática do tamanho dos blocos acima de ~800 MB.
* **Escalabilidade prática**

  * Execução viável em máquinas comuns, sem OOM (*out-of-memory*).

---

## ▶️ Como Executar

1. Clone o repositório:

```bash
git clone https://github.com/lzuhuo/conjectura-legendre.git
cd conjectura-legendre
```

2. Dê permissão de execução:

```bash
chmod +x run.sh
```

3. Execute informando o valor máximo de (n):

```bash
./run.sh 20000
```

4. Os resultados serão gerados em:

```
results_YYYYMMDD_HHMMSS/
```

E automaticamente compactados em `.zip`.

---

## 📊 Saídas Geradas

* `metrics.csv` — métricas básicas de (C(n))
* `legendre_intervals.csv` — intervalos detalhados
* `short_windows.csv` — análise de janelas curtas
* `worst_cases.csv` — intervalos com menos primos
* `variance_summary.csv` — variâncias dos resíduos
* `window_failures.csv` — janelas sem primos
* **Gráficos (`.png`)**:

  * Evolução de (C(n))
  * Lacunas máximas
  * Densidades empíricas
  * Histogramas estatísticos

---

## 🔁 Reprodutibilidade

* Pipeline totalmente automatizado via `run.sh`;
* Resultados versionáveis (`.csv` + `.png`);
* Execuções independentes do ambiente gráfico.

---

## 💡 Considerações Finais

* Evidência computacional **não equivale a prova matemática**;
* Resultados dependem do limite escolhido e do hardware;
* O projeto serve como **base para estudos avançados** em teoria analítica e computacional dos números.

Contribuições, melhorias e extensões são bem-vindas 🚀
