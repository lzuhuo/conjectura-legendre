// generate_metrics_extended.js (versão com segmented sieve adaptativo)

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

// Segmented sieve adaptativo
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

  const legendreRows = [];
  const worstCases = [];
  const windowRows = [];
  const alphas = [0.25, 0.5, 1.0];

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
    const heurCount = intervalLen / Math.log(n * n);

    legendreRows.push({
      n, L, R, primeCount, intervalLen, maxGap,
      realDensity, heuristicCountLegendre: heurCount
    });

    if (primeCount < 5) {
      worstCases.push({ n, primeCount, intervalLen, maxGap });
    }

    // Janelas curtas
    const x = n * n;
    for (const alpha of alphas) {
      const h = Math.floor(alpha * Math.sqrt(x));
      // right
      let Lr = x + 1, Rr = x + h;
      const segR = segmentedSieveAdaptive(Lr, Rr, basePrimes);
      let countR = segR.length;
      let expectedR = h / Math.log(x);
      windowRows.push({ n, x, alpha, side: 'right', h, count: countR,
                        expected: expectedR, residual: countR - expectedR });
      // left
      let Ll = Math.max(2, x - h), Rl = x - 1;
      const segL = segmentedSieveAdaptive(Ll, Rl, basePrimes);
      let countL = segL.length;
      let expectedL = h / Math.log(x);
      windowRows.push({ n, x, alpha, side: 'left', h, count: countL,
                        expected: expectedL, residual: countL - expectedL });
    }

    if (n % 1000 === 0) {
      console.log(`n=${n}: primes=${primeCount}`);
    }
  }

  // Escrever CSVs
  const legendreHeader = 'n,L,R,primeCount,intervalLen,maxGap,realDensity,heuristicCountLegendre\n';
  const legendreLines = legendreRows.map(r =>
    `${r.n},${r.L},${r.R},${r.primeCount},${r.intervalLen},${r.maxGap},${r.realDensity},${r.heuristicCountLegendre}`
  );
  fs.writeFileSync('legendre_intervals.csv', legendreHeader + legendreLines.join('\n'));

  const windowHeader = 'n,x,alpha,side,h,count,expected,residual\n';
  const windowLines = windowRows.map(r =>
    `${r.n},${r.x},${r.alpha},${r.side},${r.h},${r.count},${r.expected},${r.residual}`
  );
  fs.writeFileSync('short_windows.csv', windowHeader + windowLines.join('\n'));

  const worstHeader = 'n,primeCount,intervalLen,maxGap\n';
  const worstLines = worstCases.map(r =>
    `${r.n},${r.primeCount},${r.intervalLen},${r.maxGap}`
  );
  fs.writeFileSync('worst_cases.csv', worstHeader + worstLines.join('\n'));

  console.log('Arquivos legendre_intervals.csv, short_windows.csv, worst_cases.csv gerados.');
}

// Parametrizar via argumento
const nEnd = parseInt(process.argv[2] || "10000");
run(1, nEnd);
