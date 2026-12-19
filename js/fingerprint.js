// CanFingerprint v1 — paridad matemática exacta con scripts/build_catalog.py
// Vector de 356 floats L2-normalizado en espacio OKLab con máscara cilíndrica horizontal.

export const FP_W = 64;
export const FP_H = 128;
export const FP_LEN = 356;

const WEIGHT_X = new Float32Array(FP_W);
for (let x = 0; x < FP_W; x++) {
  WEIGHT_X[x] = Math.sqrt(Math.sin((Math.PI * (x + 0.5)) / FP_W));
}

function srgbToLinear(c) {
  return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
}

function percentile(arr, p) {
  const copy = Float32Array.from(arr);
  copy.sort();
  const idx = (p / 100) * (copy.length - 1);
  const lo = Math.floor(idx);
  const hi = Math.ceil(idx);
  if (lo === hi) return copy[lo];
  const frac = idx - lo;
  return copy[lo] * (1 - frac) + copy[hi] * frac;
}

/**
 * Extrae el descriptor CanFingerprint v1 desde un HTMLCanvasElement / HTMLImageElement / ImageBitmap.
 * Recorta el rectángulo normalizado {x, y, w, h} en [0..1] (por defecto toda la imagen).
 */
export function computeFingerprintFromSource(source, cropNorm = null) {
  const canvas = document.createElement('canvas');
  canvas.width = FP_W;
  canvas.height = FP_H;
  const ctx = canvas.getContext('2d', { willReadFrequently: true });
  const sw = source.naturalWidth || source.videoWidth || source.width;
  const sh = source.naturalHeight || source.videoHeight || source.height;

  const sx = cropNorm ? Math.max(0, Math.round(cropNorm.x * sw)) : 0;
  const sy = cropNorm ? Math.max(0, Math.round(cropNorm.y * sh)) : 0;
  const cw = cropNorm ? Math.max(1, Math.min(sw - sx, Math.round(cropNorm.w * sw))) : sw;
  const ch = cropNorm ? Math.max(1, Math.min(sh - sy, Math.round(cropNorm.h * sh))) : sh;

  ctx.imageSmoothingEnabled = true;
  ctx.imageSmoothingQuality = 'high';
  ctx.drawImage(source, sx, sy, cw, ch, 0, 0, FP_W, FP_H);

  const imgData = ctx.getImageData(0, 0, FP_W, FP_H).data;
  const N = FP_W * FP_H;
  const L = new Float32Array(N);
  const A = new Float32Array(N);
  const B = new Float32Array(N);

  for (let i = 0; i < N; i++) {
    const r = srgbToLinear(imgData[i * 4] / 255);
    const g = srgbToLinear(imgData[i * 4 + 1] / 255);
    const b = srgbToLinear(imgData[i * 4 + 2] / 255);
    const l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b;
    const m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b;
    const s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b;
    const l_ = Math.cbrt(Math.max(l, 0));
    const m_ = Math.cbrt(Math.max(m, 0));
    const s_ = Math.cbrt(Math.max(s, 0));
    L[i] = 0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_;
    A[i] = 1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_;
    B[i] = 0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_;
  }

  // Región central [x: 6..57, y: 8..119] para normalización de luz
  const cLen = (120 - 8) * (58 - 6);
  const Lc = new Float32Array(cLen);
  const Ac = new Float32Array(cLen);
  const Bc = new Float32Array(cLen);
  let ci = 0;
  for (let y = 8; y < 120; y++) {
    const rowOff = y * FP_W;
    for (let x = 6; x < 58; x++) {
      Lc[ci] = L[rowOff + x];
      Ac[ci] = A[rowOff + x];
      Bc[ci] = B[rowOff + x];
      ci++;
    }
  }
  const p10 = percentile(Lc, 10);
  const p90 = percentile(Lc, 90);
  const span = Math.max(p90 - p10, 0.15);
  const aMed = percentile(Ac, 50);
  const bMed = percentile(Bc, 50);

  const Ln = new Float32Array(N);
  const An = new Float32Array(N);
  const Bn = new Float32Array(N);
  for (let i = 0; i < N; i++) {
    const lv = ((L[i] - p10) / span) * 0.70 + 0.15;
    Ln[i] = lv < 0 ? 0 : lv > 1 ? 1 : lv;
    An[i] = A[i] - 0.5 * aMed;
    Bn[i] = B[i] - 0.5 * bMed;
  }

  const vec = new Float32Array(FP_LEN);
  let outIdx = 0;

  // 1) Rejilla espacial OKLab 6x10 sobre x:[4..59], y:[6..121] -> 180
  const x0 = 4, x1 = 60, y0 = 6, y1 = 122;
  const gw = 6, gh = 10;
  for (let ry = 0; ry < gh; ry++) {
    const sy0 = y0 + Math.floor((ry * (y1 - y0)) / gh);
    const sy1 = y0 + Math.floor(((ry + 1) * (y1 - y0)) / gh);
    for (let rx = 0; rx < gw; rx++) {
      const sx0 = x0 + Math.floor((rx * (x1 - x0)) / gw);
      const sx1 = x0 + Math.floor(((rx + 1) * (x1 - x0)) / gw);
      let wSum = 0, sL = 0, sA = 0, sB = 0;
      for (let y = sy0; y < sy1; y++) {
        const ro = y * FP_W;
        for (let x = sx0; x < sx1; x++) {
          const w = WEIGHT_X[x];
          wSum += w;
          sL += Ln[ro + x] * w;
          sA += An[ro + x] * w;
          sB += Bn[ro + x] * w;
        }
      }
      if (wSum > 1e-6) {
        vec[outIdx++] = (sL / wSum) * 0.75;
        vec[outIdx++] = (sA / wSum) * 2.3;
        vec[outIdx++] = (sB / wSum) * 2.3;
      } else {
        vec[outIdx++] = 0; vec[outIdx++] = 0; vec[outIdx++] = 0;
      }
    }
  }

  // 2) Histograma cromático zonal 4 bandas x 12 bins -> 48
  const bands = 4;
  for (let bi = 0; bi < bands; bi++) {
    const by0 = 6 + Math.floor((bi * 116) / bands);
    const by1 = 6 + Math.floor(((bi + 1) * 116) / bands);
    const hist = new Float32Array(12);
    for (let y = by0; y < by1; y++) {
      const ro = y * FP_W;
      for (let x = 4; x < 60; x++) {
        const w = WEIGHT_X[x];
        const lv = Ln[ro + x];
        const av = An[ro + x];
        const bv = Bn[ro + x];
        const chroma = Math.hypot(av, bv);
        if (chroma < 0.035) {
          if (lv < 0.32) hist[0] += w;
          else if (lv <= 0.68) hist[1] += w;
          else hist[2] += w;
        } else {
          const ang = Math.atan2(bv, av);
          const normAng = (ang + Math.PI) / (2 * Math.PI);
          let k = Math.floor(normAng * 9);
          if (k < 0) k = 0;
          if (k > 8) k = 8;
          hist[3 + k] += w * (0.5 + 4.0 * chroma);
        }
      }
    }
    let hSum = 0;
    for (let k = 0; k < 12; k++) hSum += hist[k];
    const scale = hSum > 1e-6 ? 1.35 / hSum : 0;
    for (let k = 0; k < 12; k++) vec[outIdx++] = hist[k] * scale;
  }

  // 3) Gradientes orientados Sobel 4x8x4 -> 128
  const mag = new Float32Array(N);
  const obin = new Uint8Array(N);
  for (let y = 1; y < FP_H - 1; y++) {
    const ro = y * FP_W;
    for (let x = 1; x < FP_W - 1; x++) {
      const tl = Ln[ro - FP_W + x - 1], tc = Ln[ro - FP_W + x], tr = Ln[ro - FP_W + x + 1];
      const ml = Ln[ro + x - 1], mr = Ln[ro + x + 1];
      const bl = Ln[ro + FP_W + x - 1], bc = Ln[ro + FP_W + x], br = Ln[ro + FP_W + x + 1];
      const gx = -tl + tr - 2 * ml + 2 * mr - bl + br;
      const gy = -tl - 2 * tc - tr + bl + 2 * bc + br;
      const m = Math.hypot(gx, gy);
      mag[ro + x] = m;
      let a = Math.atan2(gy, gx) % Math.PI;
      if (a < 0) a += Math.PI;
      let b = Math.floor((a / Math.PI) * 4);
      if (b > 3) b = 3;
      obin[ro + x] = b;
    }
  }

  const hog = new Float32Array(128);
  let hi = 0;
  for (let ry = 0; ry < 8; ry++) {
    const sy0 = 6 + Math.floor((ry * 116) / 8);
    const sy1 = 6 + Math.floor(((ry + 1) * 116) / 8);
    for (let rx = 0; rx < 4; rx++) {
      const sx0 = 4 + Math.floor((rx * 56) / 4);
      const sx1 = 4 + Math.floor(((rx + 1) * 56) / 4);
      for (let y = sy0; y < sy1; y++) {
        const ro = y * FP_W;
        for (let x = sx0; x < sx1; x++) {
          hog[hi + obin[ro + x]] += mag[ro + x];
        }
      }
      hi += 4;
    }
  }
  let hNorm2 = 0;
  for (let k = 0; k < 128; k++) hNorm2 += hog[k] * hog[k];
  const hScale = hNorm2 > 1e-12 ? 0.85 / Math.sqrt(hNorm2) : 0;
  for (let k = 0; k < 128; k++) vec[outIdx++] = hog[k] * hScale;

  // Normalización L2 final
  let n2 = 0;
  for (let i = 0; i < FP_LEN; i++) n2 += vec[i] * vec[i];
  const invN = n2 > 1e-16 ? 1 / Math.sqrt(n2) : 1;
  const out = new Array(FP_LEN);
  for (let i = 0; i < FP_LEN; i++) out[i] = Math.round(vec[i] * invN * 10000) / 10000;
  return out;
}

export function cosineSimilarity(a, b) {
  let dot = 0;
  const len = Math.min(a.length, b.length);
  for (let i = 0; i < len; i++) dot += a[i] * b[i];
  return dot;
}

/**
 * Busca las mejores coincidencias evaluando 7 sub-ventanas alrededor del recuadro elegido
 * (base, zoom -5%, zoom +5% y pequeños desplazamientos ±3.5%) para compensar encuadres en tienda.
 */
export function matchAgainstCatalog(source, baseCropNorm, items, topK = 8) {
  const bx = baseCropNorm.x, by = baseCropNorm.y, bw = baseCropNorm.w, bh = baseCropNorm.h;
  const windows = [
    { x: bx, y: by, w: bw, h: bh },
    { x: bx + bw * 0.04, y: by + bh * 0.03, w: bw * 0.92, h: bh * 0.94 },
    { x: bx - bw * 0.04, y: by - bh * 0.03, w: bw * 1.08, h: bh * 1.06 },
    { x: bx - bw * 0.035, y: by, w: bw, h: bh },
    { x: bx + bw * 0.035, y: by, w: bw, h: bh },
    { x: bx, y: by - bh * 0.03, w: bw, h: bh },
    { x: bx, y: by + bh * 0.03, w: bw, h: bh },
  ].map((c) => {
    const x = Math.max(0, Math.min(0.95, c.x));
    const y = Math.max(0, Math.min(0.95, c.y));
    const w = Math.max(0.05, Math.min(1 - x, c.w));
    const h = Math.max(0.05, Math.min(1 - y, c.h));
    return { x, y, w, h };
  });

  const qVecs = windows.map((win) => computeFingerprintFromSource(source, win));
  const scored = items
    .filter((it) => Array.isArray(it.fingerprint) && it.fingerprint.length === FP_LEN)
    .map((it) => {
      let best = -1;
      for (const q of qVecs) {
        const s = cosineSimilarity(q, it.fingerprint);
        if (s > best) best = s;
      }
      // Convertir coseno típico [0.35..0.98] en porcentaje intuitivo
      const pct = Math.max(0, Math.min(99, Math.round(best * 100)));
      return { item: it, score: best, pct };
    });

  scored.sort((a, b) => b.score - a.score);
  return { matches: scored.slice(0, topK), queryFingerprint: qVecs[0] };
}

/**
 * Sugiere los 2-3 colores dominantes (claves del filtro) a partir de la imagen recortada.
 */
export function suggestDominantColors(source, cropNorm = null) {
  const canvas = document.createElement('canvas');
  canvas.width = 48;
  canvas.height = 80;
  const ctx = canvas.getContext('2d', { willReadFrequently: true });
  const sw = source.naturalWidth || source.width;
  const sh = source.naturalHeight || source.height;
  const sx = cropNorm ? Math.max(0, Math.round(cropNorm.x * sw)) : 0;
  const sy = cropNorm ? Math.max(0, Math.round(cropNorm.y * sh)) : 0;
  const cw = cropNorm ? Math.max(1, Math.min(sw - sx, Math.round(cropNorm.w * sw))) : sw;
  const ch = cropNorm ? Math.max(1, Math.min(sh - sy, Math.round(cropNorm.h * sh))) : sh;
  ctx.drawImage(source, sx, sy, cw, ch, 0, 0, 48, 80);
  const d = ctx.getImageData(4, 6, 40, 68).data;
  const counts = {};
  const add = (k) => { counts[k] = (counts[k] || 0) + 1; };

  for (let i = 0; i < d.length; i += 4) {
    const r = d[i] / 255, g = d[i + 1] / 255, b = d[i + 2] / 255;
    const max = Math.max(r, g, b), min = Math.min(r, g, b);
    const delta = max - min;
    const l = (max + min) / 2;
    if (max < 0.22) { add('negro'); continue; }
    if (delta < 0.10) {
      if (l > 0.78) add('blanco');
      else add('plata');
      continue;
    }
    let h = 0;
    if (max === r) h = ((g - b) / delta) % 6;
    else if (max === g) h = (b - r) / delta + 2;
    else h = (r - g) / delta + 4;
    h = (h * 60 + 360) % 360;
    const sat = delta / (1 - Math.abs(2 * l - 1) || 1);
    if (h >= 38 && h <= 56 && sat < 0.65 && l < 0.68) add('dorado');
    else if (h < 18 || h >= 338) add('rojo');
    else if (h < 42) add('naranja');
    else if (h < 70) add('amarillo');
    else if (h < 168) add('verde');
    else if (h < 252) add('azul');
    else if (h < 305) add('morado');
    else add('rosa');
  }
  return Object.entries(counts)
    .sort((a, b) => b[1] - a[1])
    .filter(([, c]) => c > 180)
    .slice(0, 3)
    .map(([k]) => k);
}
