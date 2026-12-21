// Mis Latas — PWA offline-first para iPhone y PC

import {
  computeFingerprintFromSource,
  matchAgainstCatalog,
  suggestDominantColors,
} from './visual-match.js';
import {
  deleteCustomCan,
  deleteOverride,
  getAllCustomCans,
  getAllOverrides,
  getMeta,
  saveCustomCan,
  saveOverride,
} from './db.js';
import {
  importBackupFile,
  loadSettings,
  pullRemoteIfAvailable,
  saveSettings,
  shareOrDownloadBackup,
  syncWithGitHub,
} from './sync.js';
import {
  analyzeCanWithGemini,
  autofillCanMetadataWithGemini,
} from './gemini.js';

const COLOR_OPTIONS = [
  { key: 'rojo', label: 'Rojo' },
  { key: 'naranja', label: 'Naranja' },
  { key: 'amarillo', label: 'Amarillo' },
  { key: 'verde', label: 'Verde' },
  { key: 'azul', label: 'Azul' },
  { key: 'morado', label: 'Morado' },
  { key: 'rosa', label: 'Rosa' },
  { key: 'negro', label: 'Negro' },
  { key: 'dorado', label: 'Dorado' },
  { key: 'plata', label: 'Plata' },
  { key: 'blanco', label: 'Blanco' },
];

const state = {
  baseCatalog: [],
  customCans: [],
  overrides: new Map(),
  mergedItems: [],
  activeTab: 'collection',
  filters: {
    q: '',
    brand: '',
    color: '',
    country: '',
    format: '',
    edition: '',
    sort: 'brand',
  },
  selectedItem: null,
  editingId: null,
  // Escáner
  scanCanvas: null,
  cropNorm: { x: 0.22, y: 0.12, w: 0.56, h: 0.76 },
  lastMatches: [],
  selectedMatchIdx: 0,
  lastQueryDataUrl: null,
  lastQueryFp: null,
  liveStream: null,
  // Formulario añadir
  addPhotoDataUrl: null,
  addPhotoFp: null,
  addColors: new Set(),
};

const $ = (sel) => document.querySelector(sel);
const $$ = (sel) => Array.from(document.querySelectorAll(sel));

function normalizeText(s) {
  return String(s || '')
    .toLowerCase()
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '');
}

let toastTimer = null;
function showToast(msg, ms = 2800) {
  const el = $('#toast');
  el.textContent = msg;
  el.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { el.hidden = true; }, ms);
}

function getItemImageSrc(item) {
  if (item.photoDataUrl) return item.photoDataUrl;
  return item.image || '';
}

function updateOnlineBadge() {
  const b = $('#offlineBadge');
  if (navigator.onLine) {
    b.textContent = '● En línea';
    b.classList.add('online');
  } else {
    b.textContent = '● Offline';
    b.classList.remove('online');
  }
}

// ─────────────────────────── Carga y fusión de datos ───────────────────────────

async function loadData() {
  try {
    const resp = await fetch('./data/catalog.json', { cache: 'no-cache' });
    const data = await resp.json();
    state.baseCatalog = Array.isArray(data.items) ? data.items : [];
  } catch (err) {
    console.error('Error cargando catalog.json:', err);
    showToast('No se pudo cargar el catálogo base.');
    state.baseCatalog = [];
  }
  await reloadLocalChanges();
}

async function reloadLocalChanges() {
  const [custom, ovList] = await Promise.all([getAllCustomCans(), getAllOverrides()]);
  state.customCans = custom;
  state.overrides = new Map(ovList.map((o) => [o.id, o]));
  rebuildMerged();
  renderAll();
}

function rebuildMerged() {
  const out = [];
  for (const base of state.baseCatalog) {
    const ov = state.overrides.get(base.id);
    if (ov && ov.deleted) continue;
    out.push(ov ? { ...base, ...ov, isEdited: true } : { ...base });
  }
  for (const c of state.customCans) {
    out.push({ ...c, isCustom: true });
  }
  state.mergedItems = out;
}

function renderAll() {
  renderHeaderStats();
  renderBrandChips();
  renderColorChips();
  populateFilterDropdowns();
  renderCollection();
  renderSettingsStats();
}

function renderHeaderStats() {
  const totalUnits = state.mergedItems.reduce((s, it) => s + (Number(it.quantity) || 1), 0);
  const unique = state.mergedItems.length;
  const countries = new Set(state.mergedItems.map((i) => i.country_lang).filter(Boolean)).size;
  const brands = new Set(state.mergedItems.map((i) => i.brand).filter(Boolean)).size;
  $('#headerStats').textContent = `${unique} modelos únicos · ${totalUnits} unidades`;
  if ($('#kpiUnique')) $('#kpiUnique').textContent = String(unique);
  if ($('#kpiUnits')) $('#kpiUnits').textContent = String(totalUnits);
  if ($('#kpiCountries')) $('#kpiCountries').textContent = String(countries);
  if ($('#kpiBrands')) $('#kpiBrands').textContent = String(brands);
}

// ─────────────────────────── Filtros y Colección ───────────────────────────

function brandBucket(item) {
  const b = (item.brand || '').trim();
  if (b === 'Coca-Cola') return 'Coca-Cola';
  if (b === 'Fanta') return 'Fanta';
  if (b === 'Dr Pepper') return 'Dr Pepper';
  return 'Otras';
}

function renderBrandChips() {
  const counts = { Todas: state.mergedItems.length, 'Coca-Cola': 0, Fanta: 0, 'Dr Pepper': 0, Otras: 0 };
  for (const it of state.mergedItems) counts[brandBucket(it)]++;
  const wrap = $('#brandChips');
  wrap.innerHTML = '';
  for (const label of ['Todas', 'Coca-Cola', 'Fanta', 'Dr Pepper', 'Otras']) {
    const val = label === 'Todas' ? '' : label;
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = `chip${state.filters.brand === val ? ' active' : ''}`;
    btn.innerHTML = `${label} <span class="count">${counts[label]}</span>`;
    btn.addEventListener('click', () => {
      state.filters.brand = val;
      renderBrandChips();
      renderCollection();
    });
    wrap.appendChild(btn);
  }
}

function renderColorChips() {
  const wrap = $('#colorChips');
  wrap.innerHTML = '';
  for (const c of COLOR_OPTIONS) {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = `color-dot-btn${state.filters.color === c.key ? ' active' : ''}`;
    btn.innerHTML = `<span class="dot dot-${c.key}"></span><span>${c.label}</span>`;
    btn.addEventListener('click', () => {
      state.filters.color = state.filters.color === c.key ? '' : c.key;
      renderColorChips();
      renderCollection();
    });
    wrap.appendChild(btn);
  }
}

function populateFilterDropdowns() {
  const countries = new Set();
  const editions = new Set();
  const brands = new Set(['Coca-Cola', 'Fanta', 'Dr Pepper', 'Ocean Bomb', 'Mahou', 'San Miguel', 'Duff']);
  for (const it of state.mergedItems) {
    if (it.country_lang) countries.add(it.country_lang);
    if (it.edition) editions.add(it.edition);
    if (it.brand) brands.add(it.brand);
  }
  const fillSelect = (sel, values, current, allLabel) => {
    sel.innerHTML = `<option value="">${allLabel}</option>`;
    for (const v of Array.from(values).sort((a, b) => a.localeCompare(b, 'es'))) {
      const opt = document.createElement('option');
      opt.value = v;
      opt.textContent = v;
      if (v === current) opt.selected = true;
      sel.appendChild(opt);
    }
  };
  fillSelect($('#filterCountry'), countries, state.filters.country, 'Todos');
  fillSelect($('#filterEdition'), editions, state.filters.edition, 'Todas');

  const fillDatalist = (dl, values) => {
    dl.innerHTML = '';
    for (const v of Array.from(values).sort((a, b) => a.localeCompare(b, 'es'))) {
      const opt = document.createElement('option');
      opt.value = v;
      dl.appendChild(opt);
    }
  };
  fillDatalist($('#brandSuggestions'), brands);
  fillDatalist($('#editionSuggestions'), editions);
  fillDatalist($('#countrySuggestions'), countries);
}

function matchesFormatFilter(item, f) {
  if (!f) return true;
  const cont = normalizeText(item.container);
  const vol = Number(item.volume_ml) || 0;
  if (f === 'lata') return item.format_type === 'lata';
  if (f === 'botellin') return item.format_type === 'botellin';
  if (f === 'sleek') return cont.includes('sleek') || cont.includes('alta');
  if (f === 'slim') return cont.includes('slim') || vol === 250;
  if (f === 'mini') return cont.includes('mini') || (vol > 0 && vol <= 200);
  if (f === '355') return vol === 355 || cont.includes('355');
  if (f === '500') return vol >= 500 || cont.includes('500');
  return true;
}

function getFilteredItems() {
  const qNorm = normalizeText(state.filters.q.trim());
  const terms = qNorm ? qNorm.split(/\s+/) : [];
  let list = state.mergedItems.filter((it) => {
    if (state.filters.brand && brandBucket(it) !== state.filters.brand) return false;
    if (state.filters.color && !(it.colors || []).includes(state.filters.color)) return false;
    if (state.filters.country && it.country_lang !== state.filters.country) return false;
    if (state.filters.edition && it.edition !== state.filters.edition) return false;
    if (!matchesFormatFilter(it, state.filters.format)) return false;
    if (terms.length) {
      const hay = normalizeText([
        it.id, it.brand, it.name, it.variant, it.edition, it.container,
        it.volume_ml, it.country_lang, (it.colors || []).join(' '),
        it.distinguishing_details, it.grid_pos,
      ].join(' '));
      for (const t of terms) {
        if (!hay.includes(t)) return false;
      }
    }
    return true;
  });

  switch (state.filters.sort) {
    case 'newest':
      list.sort((a, b) => (b.updated_at || b.id).localeCompare(a.updated_at || a.id));
      break;
    case 'country':
      list.sort((a, b) => (a.country_lang || '').localeCompare(b.country_lang || '', 'es') || a.name.localeCompare(b.name, 'es'));
      break;
    case 'volume':
      list.sort((a, b) => (Number(b.volume_ml) || 0) - (Number(a.volume_ml) || 0));
      break;
    case 'qty':
      list.sort((a, b) => (Number(b.quantity) || 1) - (Number(a.quantity) || 1) || a.name.localeCompare(b.name, 'es'));
      break;
    default:
      list.sort((a, b) => (a.brand || '').localeCompare(b.brand || '', 'es') || (a.name || '').localeCompare(b.name || '', 'es'));
  }
  return list;
}

function renderCollection() {
  const activeExtras = [state.filters.country, state.filters.format, state.filters.edition].filter(Boolean).length;
  const badge = $('#activeFilterCount');
  badge.hidden = activeExtras === 0;
  badge.textContent = String(activeExtras);

  const items = getFilteredItems();
  const units = items.reduce((s, it) => s + (Number(it.quantity) || 1), 0);
  $('#resultsCount').textContent = `${items.length} modelos (${units} uds)`;

  const grid = $('#canGrid');
  grid.innerHTML = '';
  $('#emptyState').hidden = items.length > 0;

  const frag = document.createDocumentFragment();
  for (const it of items) {
    const card = document.createElement('button');
    card.type = 'button';
    card.className = 'can-card';
    const qty = Number(it.quantity) || 1;
    const showEd = it.edition && it.edition !== 'Estándar';
    const srcKind = (!it.photoDataUrl && it.image_source === 'official') ? 'official' : 'personal';
    card.innerHTML = `
      <div class="can-img-box" data-source="${srcKind}">
        <img src="${escapeAttr(getItemImageSrc(it))}" alt="${escapeAttr(it.name)}" loading="lazy" decoding="async">
        ${it.isCustom ? '<span class="badge-custom">NUEVA</span>' : ''}
        ${qty > 1 ? `<span class="badge-qty">×${qty}</span>` : ''}
        ${showEd ? `<span class="badge-ed">${escapeHtml(it.edition)}</span>` : ''}
      </div>
      <div class="can-info">
        <div class="can-title">${escapeHtml(it.name)}</div>
        <div class="can-sub">${escapeHtml(it.country_lang || it.brand)} · ${escapeHtml(String(it.volume_ml || ''))} ml</div>
      </div>
    `;
    card.addEventListener('click', () => openDetailDialog(it));
    frag.appendChild(card);
  }
  grid.appendChild(frag);
}

function escapeHtml(s) {
  return String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}
function escapeAttr(s) { return escapeHtml(s); }

// ─────────────────────────── Modal Detalle ───────────────────────────

function openDetailDialog(item) {
  state.selectedItem = item;
  const dlg = $('#canDetailDialog');
  $('#dPos').textContent = item.isCustom ? `Añadida en iPhone · ${item.id}` : `${item.id} · Cama ${item.grid_pos || ''}`;
  const imgWrap = $('#dImgWrap');
  imgWrap.classList.remove('zoomed');
  const hasOfficialToggle = !item.photoDataUrl && item.image_source === 'official' && !!item.real_image;
  imgWrap.dataset.source = hasOfficialToggle ? 'official' : (item.image_source === 'official' ? 'official' : 'personal');
  const img = $('#dImg');
  img.src = getItemImageSrc(item);
  img.alt = item.name;
  const srcToggle = $('#dSourceToggle');
  if (srcToggle) {
    srcToggle.hidden = !hasOfficialToggle;
    srcToggle.querySelectorAll('.src-toggle-btn').forEach((b) => b.classList.toggle('active', b.dataset.imgsrc === 'official'));
  }
  $('#dName').textContent = item.name;
  $('#dBrandSub').textContent = `${item.brand} · ${item.variant || ''} · ${item.edition || 'Estándar'}`;
  const qty = Number(item.quantity) || 1;
  $('#dQtyBadge').textContent = `×${qty}`;
  $('#dQtyText').textContent = qty === 1 ? '1 unidad' : `${qty} unidades`;
  $('#dDetails').textContent = item.distinguishing_details || 'Sin notas adicionales todavía.';

  const meta = [
    ['País / Idioma', item.country_lang || '—'],
    ['Capacidad', item.volume_ml ? `${item.volume_ml} ml` : '—'],
    ['Formato', item.container || item.format_type || '—'],
    ['Edición', item.edition || 'Estándar'],
  ];
  $('#dMetaList').innerHTML = meta.map(([k, v]) => `<div><dt>${escapeHtml(k)}</dt><dd>${escapeHtml(v)}</dd></div>`).join('');

  $('#dColors').innerHTML = (item.colors || [])
    .map((ck) => {
      const co = COLOR_OPTIONS.find((x) => x.key === ck);
      return `<span class="color-dot-btn"><span class="dot dot-${ck}"></span><span>${co ? co.label : ck}</span></span>`;
    })
    .join('');

  if (typeof dlg.showModal === 'function') dlg.showModal();
  else dlg.setAttribute('open', '');
}

async function adjustSelectedQty(delta) {
  const it = state.selectedItem;
  if (!it) return;
  const nextQty = Math.max(1, (Number(it.quantity) || 1) + delta);
  if (it.isCustom) {
    await saveCustomCan({ ...it, quantity: nextQty });
  } else {
    const prev = state.overrides.get(it.id) || { id: it.id };
    await saveOverride({ ...prev, id: it.id, quantity: nextQty });
  }
  await reloadLocalChanges();
  const updated = state.mergedItems.find((x) => x.id === it.id);
  if (updated) openDetailDialog(updated);
  maybeAutoSync();
}

async function deleteSelectedItem() {
  const it = state.selectedItem;
  if (!it) return;
  if (!confirm(`¿Seguro que quieres quitar "${it.name}" de tu colección?`)) return;
  if (it.isCustom) {
    await deleteCustomCan(it.id);
  } else {
    await saveOverride({ id: it.id, deleted: true });
  }
  $('#canDetailDialog').close();
  await reloadLocalChanges();
  showToast('Lata eliminada de la colección.');
  maybeAutoSync();
}

// ─────────────────────────── Utilidades de Imagen iOS ───────────────────────────

async function fileToScaledCanvas(file, maxDim = 1280) {
  let bitmap = null;
  try {
    if (window.createImageBitmap) {
      bitmap = await createImageBitmap(file, { imageOrientation: 'from-image' });
    }
  } catch {
    bitmap = null;
  }
  let src = bitmap;
  let w, h;
  if (src) {
    w = src.width; h = src.height;
  } else {
    const url = URL.createObjectURL(file);
    src = await new Promise((resolve, reject) => {
      const im = new Image();
      im.onload = () => resolve(im);
      im.onerror = reject;
      im.src = url;
    });
    w = src.naturalWidth; h = src.naturalHeight;
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }
  const scale = Math.min(1, maxDim / Math.max(w, h));
  const cw = Math.max(1, Math.round(w * scale));
  const ch = Math.max(1, Math.round(h * scale));
  const canvas = document.createElement('canvas');
  canvas.width = cw;
  canvas.height = ch;
  const ctx = canvas.getContext('2d');
  ctx.drawImage(src, 0, 0, cw, ch);
  if (bitmap && bitmap.close) bitmap.close();
  return canvas;
}

function cropCanvasToDataUrl(sourceCanvas, cropNorm, targetH = 640, quality = 0.85) {
  const sw = sourceCanvas.width;
  const sh = sourceCanvas.height;
  const sx = Math.max(0, Math.round(cropNorm.x * sw));
  const sy = Math.max(0, Math.round(cropNorm.y * sh));
  const cw = Math.max(1, Math.min(sw - sx, Math.round(cropNorm.w * sw)));
  const ch = Math.max(1, Math.min(sh - sy, Math.round(cropNorm.h * sh)));
  const scale = Math.min(1, targetH / ch);
  const out = document.createElement('canvas');
  out.width = Math.max(100, Math.round(cw * scale));
  out.height = Math.max(100, Math.round(ch * scale));
  const ctx = out.getContext('2d');
  ctx.drawImage(sourceCanvas, sx, sy, cw, ch, 0, 0, out.width, out.height);
  return out.toDataURL('image/jpeg', quality);
}

// ─────────────────────────── Escáner ¿La tengo? ───────────────────────────

async function handleScanFile(file) {
  if (!file) return;
  try {
    showToast('Cargando foto…', 1200);
    const canvas = await fileToScaledCanvas(file, 1080);
    loadScanCanvas(canvas);
  } catch (err) {
    console.error(err);
    showToast('No se pudo leer la foto.');
  }
}

function loadScanCanvas(canvas) {
  state.scanCanvas = canvas;
  const view = $('#cropCanvas');
  view.width = canvas.width;
  view.height = canvas.height;
  view.getContext('2d').drawImage(canvas, 0, 0);

  $('#cropCard').hidden = false;
  $('#matchResultsWrap').hidden = true;
  applyCropPreset('normal');
  $('#cropCard').scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function applyCropPreset(preset) {
  $$('.chip-sm[data-preset]').forEach((b) => b.classList.toggle('active', b.dataset.preset === preset));
  const c = state.scanCanvas;
  const ratio = c ? c.width / c.height : 0.75;
  if (preset === 'full') {
    state.cropNorm = { x: 0.03, y: 0.03, w: 0.94, h: 0.94 };
  } else if (preset === 'tight') {
    const h = 0.68;
    const w = Math.min(0.65, Math.max(0.28, (h * 0.50) / ratio));
    state.cropNorm = { x: (1 - w) / 2, y: (1 - h) / 2, w, h };
  } else {
    const h = 0.80;
    const w = Math.min(0.78, Math.max(0.32, (h * 0.56) / ratio));
    state.cropNorm = { x: (1 - w) / 2, y: (1 - h) / 2, w, h };
  }
  updateCropRectUI();
}

function updateCropRectUI() {
  const { x, y, w, h } = state.cropNorm;
  const el = $('#cropRect');
  el.style.left = `${x * 100}%`;
  el.style.top = `${y * 100}%`;
  el.style.width = `${w * 100}%`;
  el.style.height = `${h * 100}%`;
}

function bindCropDrag() {
  const rectEl = $('#cropRect');
  const stage = $('#cropStage');
  let drag = null;

  rectEl.addEventListener('pointerdown', (e) => {
    e.preventDefault();
    const handle = e.target.dataset ? e.target.dataset.handle : null;
    rectEl.setPointerCapture(e.pointerId);
    const bounds = stage.getBoundingClientRect();
    drag = {
      handle: handle || 'move',
      sx: e.clientX,
      sy: e.clientY,
      bw: bounds.width,
      bh: bounds.height,
      orig: { ...state.cropNorm },
    };
  });

  rectEl.addEventListener('pointermove', (e) => {
    if (!drag) return;
    const dx = (e.clientX - drag.sx) / drag.bw;
    const dy = (e.clientY - drag.sy) / drag.bh;
    let { x, y, w, h } = drag.orig;
    const minS = 0.14;

    if (drag.handle === 'move') {
      x = Math.max(0, Math.min(1 - w, x + dx));
      y = Math.max(0, Math.min(1 - h, y + dy));
    } else {
      if (drag.handle.includes('w')) {
        const nx = Math.max(0, Math.min(x + w - minS, x + dx));
        w += x - nx; x = nx;
      }
      if (drag.handle.includes('e')) {
        w = Math.max(minS, Math.min(1 - x, w + dx));
      }
      if (drag.handle.includes('n')) {
        const ny = Math.max(0, Math.min(y + h - minS, y + dy));
        h += y - ny; y = ny;
      }
      if (drag.handle.includes('s')) {
        h = Math.max(minS, Math.min(1 - y, h + dy));
      }
    }
    state.cropNorm = { x, y, w, h };
    updateCropRectUI();
  });

  const end = () => { drag = null; };
  rectEl.addEventListener('pointerup', end);
  rectEl.addEventListener('pointercancel', end);
}

function runVisualMatch() {
  if (!state.scanCanvas) return;
  const { matches, queryFingerprint } = matchAgainstCatalog(
    state.scanCanvas,
    state.cropNorm,
    state.mergedItems,
    8
  );
  state.lastMatches = matches;
  state.lastQueryFp = queryFingerprint;
  state.lastQueryDataUrl = cropCanvasToDataUrl(state.scanCanvas, state.cropNorm, 640, 0.85);
  state.selectedMatchIdx = 0;

  $('#geminiOutput').hidden = true;
  $('#matchResultsWrap').hidden = false;
  renderMatchResults();
  $('#matchResultsWrap').scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function renderMatchResults() {
  const matches = state.lastMatches;
  if (!matches.length) return;
  const top = matches[0];
  const banner = $('#verdictBanner');
  banner.className = 'verdict-banner ';
  if (top.pct >= 84) {
    banner.classList.add('verdict-high');
    banner.textContent = `🟢 Coincidencia muy alta (${top.pct}%) — Revisa idioma, ml y microdetalles abajo.`;
  } else if (top.pct >= 68) {
    banner.classList.add('verdict-mid');
    banner.textContent = `🟡 Parecida (${top.pct}%) — Puede ser variante de país, tamaño o logo.`;
  } else {
    banner.classList.add('verdict-low');
    banner.textContent = `🔵 Poca similitud (${top.pct}%) — ¡Tiene pinta de ser nueva en tu colección!`;
  }

  renderComparator();

  const listEl = $('#matchList');
  listEl.innerHTML = '';
  matches.forEach((m, idx) => {
    const row = document.createElement('button');
    row.type = 'button';
    row.className = `match-row${idx === state.selectedMatchIdx ? ' selected' : ''}`;
    row.innerHTML = `
      <img src="${escapeAttr(getItemImageSrc(m.item))}" alt="${escapeAttr(m.item.name)}">
      <div>
        <div class="match-row-title">${escapeHtml(m.item.name)}</div>
        <div class="match-row-sub">${escapeHtml(m.item.country_lang || '')} · ${escapeHtml(String(m.item.volume_ml || ''))} ml · ${escapeHtml(m.item.edition || '')}</div>
      </div>
      <div class="match-pct">${m.pct}%</div>
    `;
    row.addEventListener('click', () => {
      state.selectedMatchIdx = idx;
      renderMatchResults();
    });
    listEl.appendChild(row);
  });
}

function renderComparator() {
  const sel = state.lastMatches[state.selectedMatchIdx];
  if (!sel) return;
  const it = sel.item;
  $('#compareQueryImg').src = state.lastQueryDataUrl;
  $('#compareMatchImg').src = getItemImageSrc(it);
  $('#compareScorePill').textContent = `${sel.pct}% similar`;
  $('#compareDiffBox').innerHTML = `
    <strong>${escapeHtml(it.name)}</strong>
    <div class="diff-tags">
      <span class="diff-tag">🌍 ${escapeHtml(it.country_lang || '—')}</span>
      <span class="diff-tag">📏 ${escapeHtml(String(it.volume_ml || ''))} ml</span>
      <span class="diff-tag">✨ ${escapeHtml(it.edition || 'Estándar')}</span>
      ${Number(it.quantity) > 1 ? `<span class="diff-tag">×${it.quantity} en casa</span>` : ''}
    </div>
    <div>${escapeHtml(it.distinguishing_details || '')}</div>
  `;
}

async function handleGeminiCheck() {
  if (!state.lastQueryDataUrl) return;
  const out = $('#geminiOutput');
  out.hidden = false;
  out.textContent = 'Consultando Lupa IA (Gemini)…';
  try {
    const summary = state.lastMatches.slice(0, 8)
      .map((m) => `- ${m.item.id}: ${m.item.name} | ${m.item.variant} | ${m.item.country_lang} | ${m.item.volume_ml}ml | ${m.item.edition} | ${m.item.distinguishing_details}`)
      .join('\n');
    const text = await analyzeCanWithGemini(state.lastQueryDataUrl, summary);
    out.textContent = text;
  } catch (err) {
    out.textContent = `⚠️ ${err.message || err}`;
  }
}

async function openLiveCamera() {
  if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
    showToast('Cámara en vivo requiere HTTPS o localhost. Usa "Hacer foto".');
    return;
  }
  try {
    const stream = await navigator.mediaDevices.getUserMedia({
      video: { facingMode: 'environment' },
      audio: false,
    });
    state.liveStream = stream;
    const video = $('#liveCamVideo');
    video.srcObject = stream;
    $('#liveCamCard').hidden = false;
  } catch {
    showToast('No se pudo abrir la cámara en vivo. Usa "Hacer foto".');
  }
}

function closeLiveCamera() {
  if (state.liveStream) {
    state.liveStream.getTracks().forEach((t) => t.stop());
    state.liveStream = null;
  }
  $('#liveCamCard').hidden = true;
}

function captureLiveFrame() {
  const video = $('#liveCamVideo');
  const vw = video.videoWidth || 720;
  const vh = video.videoHeight || 960;
  const c = document.createElement('canvas');
  c.width = vw; c.height = vh;
  c.getContext('2d').drawImage(video, 0, 0, vw, vh);
  closeLiveCamera();
  loadScanCanvas(c);
}

// ─────────────────────────── Formulario Añadir / Editar ───────────────────────────

function renderFormColorPicker() {
  const wrap = $('#formColorPicker');
  wrap.innerHTML = '';
  for (const c of COLOR_OPTIONS) {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = `color-dot-btn${state.addColors.has(c.key) ? ' active' : ''}`;
    btn.innerHTML = `<span class="dot dot-${c.key}"></span><span>${c.label}</span>`;
    btn.addEventListener('click', () => {
      if (state.addColors.has(c.key)) state.addColors.delete(c.key);
      else state.addColors.add(c.key);
      renderFormColorPicker();
    });
    wrap.appendChild(btn);
  }
}

function resetAddForm() {
  state.editingId = null;
  state.addPhotoDataUrl = null;
  state.addPhotoFp = null;
  state.addColors = new Set();
  $('#addCanForm').reset();
  $('#fEdition').value = 'Estándar';
  $('#fVolume').value = '330';
  $('#fQuantity').value = '1';
  $('#addFormTitle').textContent = 'Añadir lata o botellín';
  $('#cancelEditBtn').hidden = true;
  $('#addPhotoPreview').innerHTML = '<span>Sin foto todavía</span>';
  renderFormColorPicker();
}

function startEditItem(item) {
  $('#canDetailDialog').close();
  state.editingId = item.id;
  state.addPhotoDataUrl = item.photoDataUrl || null;
  state.addPhotoFp = item.fingerprint || null;
  state.addColors = new Set(item.colors || []);
  $('#addFormTitle').textContent = `Editando ${item.id}`;
  $('#cancelEditBtn').hidden = false;
  $('#fBrand').value = item.brand || '';
  $('#fName').value = item.name || '';
  $('#fVariant').value = item.variant || '';
  $('#fEdition').value = item.edition || 'Estándar';
  $('#fFormatType').value = item.format_type || 'lata';
  $('#fContainer').value = item.container || 'Lata estándar (330 ml)';
  $('#fVolume').value = String(item.volume_ml || 330);
  $('#fQuantity').value = String(item.quantity || 1);
  $('#fCountry').value = item.country_lang || '';
  $('#fDetails').value = item.distinguishing_details || '';
  $('#addPhotoPreview').innerHTML = `<img src="${escapeAttr(getItemImageSrc(item))}" alt="">`;
  renderFormColorPicker();
  switchTab('add');
}

async function handleAddPhotoFile(file) {
  if (!file) return;
  const canvas = await fileToScaledCanvas(file, 960);
  const dataUrl = cropCanvasToDataUrl(canvas, { x: 0, y: 0, w: 1, h: 1 }, 640, 0.85);
  state.addPhotoDataUrl = dataUrl;
  state.addPhotoFp = computeFingerprintFromSource(canvas);
  const suggested = suggestDominantColors(canvas);
  state.addColors = new Set(suggested);
  $('#addPhotoPreview').innerHTML = `<img src="${dataUrl}" alt="">`;
  renderFormColorPicker();
  showToast('Foto lista y huella visual calculada.');
}

async function handleAddGeminiAutofill() {
  if (!state.addPhotoDataUrl) {
    showToast('Haz o elige primero una foto de la lata.');
    return;
  }
  showToast('Leyendo detalles con Gemini IA…', 3500);
  try {
    const info = await autofillCanMetadataWithGemini(state.addPhotoDataUrl);
    if (info.brand) $('#fBrand').value = info.brand;
    if (info.name) $('#fName').value = info.name;
    if (info.variant) $('#fVariant').value = info.variant;
    if (info.edition) $('#fEdition').value = info.edition;
    if (info.format_type) $('#fFormatType').value = info.format_type;
    if (info.container) $('#fContainer').value = info.container;
    if (info.volume_ml) $('#fVolume').value = String(info.volume_ml);
    if (info.country_lang) $('#fCountry').value = info.country_lang;
    if (info.distinguishing_details) $('#fDetails').value = info.distinguishing_details;
    if (Array.isArray(info.colors) && info.colors.length) {
      state.addColors = new Set(info.colors);
      renderFormColorPicker();
    }
    showToast('✨ Campos autorrellenados. Revísalos y guarda.');
  } catch (err) {
    showToast(`⚠️ ${err.message || err}`, 4000);
  }
}

async function handleSaveCanForm(e) {
  e.preventDefault();
  const payload = {
    brand: $('#fBrand').value.trim(),
    name: $('#fName').value.trim(),
    variant: $('#fVariant').value.trim() || 'Sabor Original',
    edition: $('#fEdition').value.trim() || 'Estándar',
    format_type: $('#fFormatType').value,
    container: $('#fContainer').value,
    volume_ml: Number($('#fVolume').value) || 330,
    quantity: Math.max(1, Number($('#fQuantity').value) || 1),
    country_lang: $('#fCountry').value.trim() || 'España (ES)',
    colors: Array.from(state.addColors),
    distinguishing_details: $('#fDetails').value.trim(),
  };

  if (state.editingId) {
    const id = state.editingId;
    const isBase = state.baseCatalog.some((b) => b.id === id);
    if (isBase) {
      const ov = { ...(state.overrides.get(id) || {}), id, ...payload };
      if (state.addPhotoDataUrl) {
        ov.photoDataUrl = state.addPhotoDataUrl;
        if (state.addPhotoFp) ov.fingerprint = state.addPhotoFp;
      }
      await saveOverride(ov);
    } else {
      const existing = state.customCans.find((c) => c.id === id) || { id };
      await saveCustomCan({
        ...existing,
        ...payload,
        photoDataUrl: state.addPhotoDataUrl || existing.photoDataUrl,
        fingerprint: state.addPhotoFp || existing.fingerprint,
      });
    }
    showToast('Cambios guardados.');
  } else {
    if (!state.addPhotoDataUrl) {
      showToast('Añade una foto de la lata para guardarla.');
      return;
    }
    const id = `custom-${Date.now()}`;
    await saveCustomCan({
      id,
      grid_pos: 'iPhone',
      ...payload,
      photoDataUrl: state.addPhotoDataUrl,
      fingerprint: state.addPhotoFp,
      created_at: new Date().toISOString(),
    });
    showToast('¡Lata añadida a tu colección!');
  }

  resetAddForm();
  await reloadLocalChanges();
  switchTab('collection');
  maybeAutoSync();
}

// ─────────────────────────── Ajustes, Copia y Sync ───────────────────────────

function loadSettingsIntoUI() {
  const s = loadSettings();
  $('#setGhRepo').value = s.ghRepo || 'chonchi-dev/mis-latas';
  $('#setGhBranch').value = s.ghBranch || 'main';
  $('#setGhToken').value = s.ghToken || '';
  $('#setGhAutoSync').checked = !!s.ghAutoSync;
  $('#setGeminiKey').value = s.geminiKey || '';
}

async function renderSettingsStats() {
  const lastSync = await getMeta('last_gh_sync');
  const totalUnits = state.mergedItems.reduce((s, it) => s + (Number(it.quantity) || 1), 0);
  $('#settingsStats').innerHTML = `
    <div class="stat-tile"><strong>${state.baseCatalog.length}</strong><span>Base (fotos PC)</span></div>
    <div class="stat-tile"><strong>${state.customCans.length}</strong><span>Añadidas en iPhone</span></div>
    <div class="stat-tile"><strong>${state.overrides.size}</strong><span>Ediciones locales</span></div>
    <div class="stat-tile"><strong>${totalUnits}</strong><span>Unidades totales</span></div>
  `;
  $('#syncStatusText').textContent = lastSync
    ? `Última sincronización: ${new Date(lastSync).toLocaleString('es-ES')}`
    : 'Aún no se ha sincronizado con GitHub.';
}

async function maybeAutoSync() {
  const s = loadSettings();
  if (s.ghAutoSync && s.ghToken && navigator.onLine) {
    try {
      await syncWithGitHub();
      renderSettingsStats();
    } catch (err) {
      console.warn('Auto-sync pendiente:', err.message);
    }
  }
}

// ─────────────────────────── Navegación y Arranque ───────────────────────────

function switchTab(name) {
  state.activeTab = name;
  $$('.tab-btn').forEach((b) => b.classList.toggle('active', b.dataset.tab === name));
  $$('.tab-panel').forEach((p) => p.classList.toggle('active', p.id === `tab-${name}`));
  if (name !== 'scan') closeLiveCamera();
  window.scrollTo({ top: 0, behavior: 'instant' });
}

function registerSW() {
  if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('./sw.js').catch((err) => console.warn('SW:', err));
  }
}

function bindEvents() {
  window.addEventListener('online', updateOnlineBadge);
  window.addEventListener('offline', updateOnlineBadge);

  $$('.tab-btn').forEach((b) => b.addEventListener('click', () => switchTab(b.dataset.tab)));

  // Search & filters
  const searchInput = $('#searchInput');
  searchInput.addEventListener('input', () => {
    state.filters.q = searchInput.value;
    $('#clearSearchBtn').hidden = !searchInput.value;
    renderCollection();
  });
  $('#clearSearchBtn').addEventListener('click', () => {
    searchInput.value = '';
    state.filters.q = '';
    $('#clearSearchBtn').hidden = true;
    renderCollection();
  });
  $('#filterCountry').addEventListener('change', (e) => { state.filters.country = e.target.value; renderCollection(); });
  $('#filterFormat').addEventListener('change', (e) => { state.filters.format = e.target.value; renderCollection(); });
  $('#filterEdition').addEventListener('change', (e) => { state.filters.edition = e.target.value; renderCollection(); });
  $('#sortOrder').addEventListener('change', (e) => { state.filters.sort = e.target.value; renderCollection(); });

  const resetAll = () => {
    state.filters = { q: '', brand: '', color: '', country: '', format: '', edition: '', sort: 'brand' };
    searchInput.value = '';
    $('#clearSearchBtn').hidden = true;
    $('#sortOrder').value = 'brand';
    renderAll();
  };
  $('#resetFiltersBtn').addEventListener('click', resetAll);
  $('#emptyResetBtn').addEventListener('click', resetAll);

  // Detail modal
  $('#dCloseBtn').addEventListener('click', () => $('#canDetailDialog').close());
  $('#canDetailDialog').addEventListener('click', (e) => {
    if (e.target === $('#canDetailDialog')) $('#canDetailDialog').close();
  });
  $('#dImgWrap').addEventListener('click', (e) => {
    if (e.target.closest('.photo-source-toggle')) return;
    $('#dImgWrap').classList.toggle('zoomed');
  });
  $$('#dSourceToggle .src-toggle-btn').forEach((b) => b.addEventListener('click', (e) => {
    e.stopPropagation();
    const it = state.selectedItem; if (!it) return;
    const mode = b.dataset.imgsrc;
    $$('#dSourceToggle .src-toggle-btn').forEach((x) => x.classList.toggle('active', x === b));
    $('#dImg').src = mode === 'real' && it.real_image ? it.real_image : getItemImageSrc(it);
    $('#dImgWrap').dataset.source = mode === 'real' ? 'personal' : 'official';
    $('#dImgWrap').classList.remove('zoomed');
  }));

  // Theme & Density controls
  const applyTheme = (t) => {
    if (t === 'light' || t === 'dark') document.documentElement.dataset.theme = t;
    else delete document.documentElement.dataset.theme;
    const isLight = t === 'light' || (!t && window.matchMedia('(prefers-color-scheme: light)').matches);
    const tb = $('#themeToggleBtn');
    if (tb) tb.textContent = isLight ? '🌙' : '☀️';
  };
  applyTheme(localStorage.getItem('ml_theme') || '');
  $('#themeToggleBtn')?.addEventListener('click', () => {
    const cur = document.documentElement.dataset.theme;
    const isLight = cur === 'light' || (!cur && window.matchMedia('(prefers-color-scheme: light)').matches);
    const next = isLight ? 'dark' : 'light';
    localStorage.setItem('ml_theme', next);
    applyTheme(next);
  });
  const savedDensity = localStorage.getItem('ml_density') || 'normal';
  $('#canGrid')?.classList.toggle('compact', savedDensity === 'compact');
  $$('.density-btn').forEach((b) => {
    b.classList.toggle('active', b.dataset.density === savedDensity);
    b.addEventListener('click', () => {
      const d = b.dataset.density;
      localStorage.setItem('ml_density', d);
      $('#canGrid')?.classList.toggle('compact', d === 'compact');
      $$('.density-btn').forEach((x) => x.classList.toggle('active', x === b));
    });
  });
  $('#dMinusBtn').addEventListener('click', () => adjustSelectedQty(-1));
  $('#dPlusBtn').addEventListener('click', () => adjustSelectedQty(1));
  $('#dEditBtn').addEventListener('click', () => state.selectedItem && startEditItem(state.selectedItem));
  $('#dDeleteBtn').addEventListener('click', deleteSelectedItem);

  // Scanner
  $('#scanCameraInput').addEventListener('change', (e) => { handleScanFile(e.target.files[0]); e.target.value = ''; });
  $('#scanGalleryInput').addEventListener('change', (e) => { handleScanFile(e.target.files[0]); e.target.value = ''; });
  $('#liveCamBtn').addEventListener('click', openLiveCamera);
  $('#liveCloseBtn').addEventListener('click', closeLiveCamera);
  $('#liveCaptureBtn').addEventListener('click', captureLiveFrame);
  $$('.chip-sm[data-preset]').forEach((b) => b.addEventListener('click', () => applyCropPreset(b.dataset.preset)));
  bindCropDrag();
  $('#runMatchBtn').addEventListener('click', runVisualMatch);
  $('#useScanForAddBtn').addEventListener('click', () => {
    if (!state.scanCanvas) return;
    resetAddForm();
    const url = cropCanvasToDataUrl(state.scanCanvas, state.cropNorm, 640, 0.85);
    state.addPhotoDataUrl = url;
    state.addPhotoFp = computeFingerprintFromSource(state.scanCanvas, state.cropNorm);
    state.addColors = new Set(suggestDominantColors(state.scanCanvas, state.cropNorm));
    $('#addPhotoPreview').innerHTML = `<img src="${url}" alt="">`;
    renderFormColorPicker();
    switchTab('add');
  });
  $('#geminiCheckBtn').addEventListener('click', handleGeminiCheck);

  // Add form
  $('#addCameraInput').addEventListener('change', (e) => { handleAddPhotoFile(e.target.files[0]); e.target.value = ''; });
  $('#addGalleryInput').addEventListener('change', (e) => { handleAddPhotoFile(e.target.files[0]); e.target.value = ''; });
  $('#addGeminiFillBtn').addEventListener('click', handleAddGeminiAutofill);
  $('#addCanForm').addEventListener('submit', handleSaveCanForm);
  $('#cancelEditBtn').addEventListener('click', () => { resetAddForm(); switchTab('collection'); });

  // Settings / Backup / Sync
  $('#exportBackupBtn').addEventListener('click', async () => {
    try {
      const res = await shareOrDownloadBackup();
      if (res.method === 'share') showToast('Copia compartida correctamente.');
      else if (res.method === 'download') showToast(`Descargada ${res.fileName}`);
    } catch (err) {
      showToast(`Error exportando: ${err.message}`);
    }
  });
  $('#importBackupInput').addEventListener('change', async (e) => {
    const f = e.target.files[0];
    e.target.value = '';
    if (!f) return;
    try {
      const res = await importBackupFile(f);
      await reloadLocalChanges();
      showToast(`Importadas ${res.addedCustom} latas nuevas y ${res.updatedOverrides} ediciones.`);
    } catch (err) {
      showToast(`Error importando: ${err.message}`);
    }
  });
  $('#saveSettingsBtn').addEventListener('click', () => {
    saveSettings({
      ghRepo: $('#setGhRepo').value.trim(),
      ghBranch: $('#setGhBranch').value.trim() || 'main',
      ghToken: $('#setGhToken').value.trim(),
      ghAutoSync: $('#setGhAutoSync').checked,
    });
    showToast('Ajustes de GitHub guardados.');
  });
  $('#saveGeminiBtn').addEventListener('click', () => {
    saveSettings({ geminiKey: $('#setGeminiKey').value.trim() });
    showToast('Clave Gemini guardada en este dispositivo.');
  });
  $('#syncNowBtn').addEventListener('click', async () => {
    saveSettings({
      ghRepo: $('#setGhRepo').value.trim(),
      ghBranch: $('#setGhBranch').value.trim() || 'main',
      ghToken: $('#setGhToken').value.trim(),
      ghAutoSync: $('#setGhAutoSync').checked,
    });
    $('#syncStatusText').textContent = 'Sincronizando…';
    try {
      const res = await syncWithGitHub((m) => { $('#syncStatusText').textContent = m; });
      await reloadLocalChanges();
      showToast(`Sync OK (${res.totalCustom} nuevas, ${res.uploadedImages} fotos subidas).`);
    } catch (err) {
      $('#syncStatusText').textContent = `⚠️ ${err.message}`;
      showToast(`Error sync: ${err.message}`, 4000);
    }
  });
  $('#refreshCacheBtn').addEventListener('click', async () => {
    if ('serviceWorker' in navigator) {
      const reg = await navigator.serviceWorker.getRegistration();
      if (reg) await reg.update();
    }
    await loadData();
    showToast('Catálogo y caché offline actualizados.');
  });
}

// Init
async function init() {
  window.addEventListener('error', (ev) => {
    const st = $('#headerStats');
    if (st && st.textContent.includes('Cargando')) st.textContent = 'Error al iniciar — recarga';
    console.error('Runtime error:', ev.message);
  });
  updateOnlineBadge();
  renderFormColorPicker();
  loadSettingsIntoUI();
  bindEvents();
  registerSW();
  await loadData();
  // Pull silencioso si hay nube configurada
  const pulled = await pullRemoteIfAvailable();
  if (pulled && (pulled.addedCustom || pulled.updatedOverrides)) {
    await reloadLocalChanges();
  }
}

init();
