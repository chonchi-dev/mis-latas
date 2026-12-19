// Copia de seguridad JSON (hoja nativa iOS navigator.share) + Sincronización automática con GitHub.

import { exportLocalBundle, getAllCustomCans, getAllOverrides, importLocalBundle, setMeta } from './db.js';

const STORAGE_KEY = 'mis_latas_settings_v1';

export function loadSettings() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return defaultSettings();
    return { ...defaultSettings(), ...JSON.parse(raw) };
  } catch {
    return defaultSettings();
  }
}

export function defaultSettings() {
  return {
    ghRepo: 'chonchi-dev/mis-latas',
    ghBranch: 'main',
    ghToken: '',
    ghAutoSync: true,
    geminiKey: '',
  };
}

export function saveSettings(partial) {
  const next = { ...loadSettings(), ...partial };
  localStorage.setItem(STORAGE_KEY, JSON.stringify(next));
  return next;
}

export async function shareOrDownloadBackup() {
  const bundle = await exportLocalBundle();
  const stamp = new Date().toISOString().slice(0, 10);
  const fileName = `mis-latas-backup-${stamp}.json`;
  const jsonText = JSON.stringify(bundle, null, 2);
  const blob = new Blob([jsonText], { type: 'application/json' });
  const file = new File([blob], fileName, { type: 'application/json' });

  if (navigator.canShare && navigator.canShare({ files: [file] })) {
    try {
      await navigator.share({
        title: 'Copia de seguridad — Mis Latas',
        text: `Backup con ${bundle.custom_cans.length} latas añadidas y ${bundle.overrides.length} ediciones.`,
        files: [file],
      });
      return { method: 'share', fileName, bundle };
    } catch (err) {
      if (err && err.name === 'AbortError') return { method: 'cancelled', fileName, bundle };
    }
  }

  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = fileName;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 4000);
  return { method: 'download', fileName, bundle };
}

export async function importBackupFile(file) {
  const text = await file.text();
  const parsed = JSON.parse(text);
  return importLocalBundle(parsed);
}

// ─────────────────────────── GitHub Contents API ───────────────────────────

function toBase64Utf8(str) {
  const bytes = new TextEncoder().encode(str);
  let bin = '';
  for (let i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
  return btoa(bin);
}

function fromBase64Utf8(b64) {
  const clean = b64.replace(/\s+/g, '');
  const bin = atob(clean);
  const bytes = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
  return new TextDecoder().decode(bytes);
}

async function ghRequest(path, { method = 'GET', body = null, settings }) {
  const token = (settings.ghToken || '').trim();
  const repo = (settings.ghRepo || '').trim().replace(/^https?:\/\/github\.com\//, '').replace(/\.git$/, '');
  const headers = {
    Accept: 'application/vnd.github+json',
    'X-GitHub-Api-Version': '2022-11-28',
  };
  if (token) headers.Authorization = `Bearer ${token}`;
  if (body) headers['Content-Type'] = 'application/json';
  const res = await fetch(`https://api.github.com/repos/${repo}/contents/${path}`, {
    method,
    headers,
    body: body ? JSON.stringify(body) : undefined,
  });
  return res;
}

async function getRemoteFile(path, settings) {
  const branch = encodeURIComponent(settings.ghBranch || 'main');
  const res = await ghRequest(`${path}?ref=${branch}`, { settings });
  if (res.status === 404) return null;
  if (!res.ok) throw new Error(`GitHub ${res.status}: ${await res.text()}`);
  return res.json();
}

async function putRemoteFile(path, base64Content, message, settings, sha = null) {
  const payload = {
    message,
    content: base64Content,
    branch: settings.ghBranch || 'main',
  };
  if (sha) payload.sha = sha;
  const res = await ghRequest(path, { method: 'PUT', body: payload, settings });
  if (!res.ok) throw new Error(`Error subiendo ${path}: GitHub ${res.status}`);
  return res.json();
}

export async function syncWithGitHub(onProgress = () => {}) {
  const settings = loadSettings();
  if (!settings.ghRepo || !settings.ghToken) {
    throw new Error('Configura primero el repositorio y el token de GitHub.');
  }

  onProgress('Consultando nube en GitHub…');
  const remoteMeta = await getRemoteFile('data/custom_cans.json', settings);
  let remoteBundle = { custom_cans: [], overrides: [] };
  if (remoteMeta && remoteMeta.content) {
    try {
      remoteBundle = JSON.parse(fromBase64Utf8(remoteMeta.content));
    } catch {
      remoteBundle = { custom_cans: [], overrides: [] };
    }
  }

  // Fusionar remoto → local primero
  if (remoteBundle.custom_cans?.length || remoteBundle.overrides?.length) {
    await importLocalBundle(remoteBundle);
  }

  const localCustom = await getAllCustomCans();
  const localOverrides = await getAllOverrides();

  // Subir imágenes nuevas que estén en dataURL y no en GitHub todavía
  const cleanCustomForRemote = [];
  let uploadedImages = 0;
  for (const c of localCustom) {
    const copy = { ...c };
    if (c.photoDataUrl && c.photoDataUrl.startsWith('data:image/')) {
      const remoteImgPath = `images/custom/${c.id}.jpg`;
      const needsUpload = !c.remoteImagePath;
      if (needsUpload) {
        onProgress(`Subiendo foto ${c.name || c.id}…`);
        const existing = await getRemoteFile(remoteImgPath, settings);
        const b64 = c.photoDataUrl.split(',')[1];
        await putRemoteFile(remoteImgPath, b64, `Añade foto ${c.id}`, settings, existing ? existing.sha : null);
        uploadedImages++;
      }
      copy.image = remoteImgPath;
      copy.remoteImagePath = remoteImgPath;
      delete copy.photoDataUrl; // No inflar el JSON remoto con base64
    }
    cleanCustomForRemote.push(copy);
  }

  const outBundle = {
    schema: 'mis-latas-custom-v1',
    updated_at: new Date().toISOString(),
    custom_cans: cleanCustomForRemote,
    overrides: localOverrides,
  };

  onProgress('Actualizando data/custom_cans.json…');
  const latestMeta = await getRemoteFile('data/custom_cans.json', settings);
  await putRemoteFile(
    'data/custom_cans.json',
    toBase64Utf8(JSON.stringify(outBundle, null, 2)),
    `Sincroniza colección (${cleanCustomForRemote.length} nuevas, ${localOverrides.length} edits)`,
    settings,
    latestMeta ? latestMeta.sha : null
  );

  const now = new Date().toISOString();
  await setMeta('last_gh_sync', now);
  return {
    uploadedImages,
    totalCustom: cleanCustomForRemote.length,
    totalOverrides: localOverrides.length,
    syncedAt: now,
  };
}

export async function pullRemoteIfAvailable() {
  const settings = loadSettings();
  if (!settings.ghRepo || !settings.ghToken || !navigator.onLine) return null;
  try {
    const remoteMeta = await getRemoteFile('data/custom_cans.json', settings);
    if (!remoteMeta || !remoteMeta.content) return null;
    const bundle = JSON.parse(fromBase64Utf8(remoteMeta.content));
    return await importLocalBundle(bundle);
  } catch {
    return null;
  }
}
