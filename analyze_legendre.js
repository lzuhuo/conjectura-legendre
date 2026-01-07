// analyze_legendre.js (versão com segmented sieve adaptativo)

const fs = require('fs');

// Sieve simples até limite (para base de primos)
function simpleSieve(limit) {
  const mark = new Uint8Array(limit + 1);
  mark.fill(1);
  mark[0] = mark[1] = 0;
  for (let p = 2; p * p <= limit; p++) {
    if (mark[p]) {
      for (let j = p * p; j <= limit; j += p) mark[j] = 0;
    }
  }
  const primes = [];
  for (let i = 2; i <= limit; i++) if (mark[i]) primes.push(i);
  return primes;
}

// Segmented sieve adaptativo para intervalo [L,R]
function segmentedSieveAdaptive(L, R, basePrimes) {
  let blockSize = 1e6; // tamanho inicial
  const primes = [];

  for (let low = L; low <= R; low += blockSize) {
    let high = Math.min(low + blockSize - 1, R);
    let mark = new Uint8Array(high - low + 1);
    mark.fill(1);

    for (const p of basePrimes) {
      if (p * p > high) break;
      let start = Math.max(p * p, Math.ceil(low / p) * p);
      for (let j = start; j <= high; j += p) {
        mark[j - low] = 0;
      }
    }

    for (let i = 0; i < mark.length; i++) {
      if (mark[i]) primes.push(low + i);
    }

    // Monitorar memória
    const mem = process.memoryUsage().heapUsed / 1024 / 1024;
    if (mem > 800) {
      blockSize = Math.max(1e5, Math.floor(blockSize / 2));
      console.log(`⚠️ Memória alta (${mem.toFixed(2)} MB). Reduzindo blockSize para ${blockSize}`);
    }
  }

  return primes;
}

function run(nStart, nEnd) {
  const baseLimit = Math.floor(Math.sqrt((nEnd + 1) * (nEnd + 1))) + 1;
  const basePrimes = simpleSieve(baseLimit);

  const rows = [];
  let minC = Infinity, maxC = -Infinity, sumC = 0;

  for (let n = nStart; n <= nEnd; n++) {
    const L = n * n + 1;
    const R = (n + 1) * (n + 1) - 1;
    const segPrimes = segmentedSieveAdaptive(L, R, basePrimes);
    const primeCount = segPrimes.length;
    const intervalLen = R - L + 1;

    // Máxima lacuna
    let maxGap = 0;
    for (let i = 1; i < segPrimes.length; i++) {
      const g = segPrimes[i] - segPrimes[i - 1];
      if (g > maxGap) maxGap = g;
    }

    const realDensity = primeCount / intervalLen;
    const heurDensity = 1 / Math.log(n * n);
    const C = realDensity / heurDensity;

    rows.push({ n, C, primeCount, intervalLen, realDensity, heurDensity, maxGap });

    if (C < minC) minC = C;
    if (C > maxC) maxC = C;
    sumC += C;

    if (n % 1000 === 0) {
      console.log(`Progresso n=${n}: C=${C.toFixed(3)} primes=${primeCount}`);
    }
  }

  const meanC = sumC / (nEnd - nStart + 1);
  console.log(`Resumo para n=${nStart}..${nEnd}`);
  console.log(`  Min C = ${minC.toFixed(3)}`);
  console.log(`  Max C = ${maxC.toFixed(3)}`);
  console.log(`  Média C = ${meanC.toFixed(3)}`);

  // Escrever CSV
  const header = 'n,C,primeCount,intervalLen,realDensity,heuristicDensity,maxGap\n';
  const lines = rows.map(r =>
    `${r.n},${r.C},${r.primeCount},${r.intervalLen},${r.realDensity},${r.heurDensity},${r.maxGap}`
  );
  fs.writeFileSync('metrics.csv', header + lines.join('\n'));
  console.log('Arquivo metrics.csv gerado.');
}

// Parametrizar via argumento
const nEnd = parseInt(process.argv[2] || "10000");
run(1, nEnd);
