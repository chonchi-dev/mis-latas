// Capa de persistencia local IndexedDB para altas nuevas, ediciones y bajas (100% offline).

const DB_NAME = 'mis_latas_db_v1';
const DB_VERSION = 1;
const STORE_CUSTOM = 'custom_cans';      // Latas nuevas creadas en el iPhone (con photoDataUrl)
const STORE_OVERRIDES = 'overrides';     // Ediciones sobre latas del catálogo base (o {id, deleted: true})
const STORE_META = 'meta';               // Metadatos internos (última sync, sha, etc.)

let _dbPromise = null;

function openDB() {
  if (_dbPromise) return _dbPromise;
  _dbPromise = new Promise((resolve, reject) => {
    const req = indexedDB.open(DB_NAME, DB_VERSION);
    req.onupgradeneeded = () => {
      const db = req.result;
      if (!db.objectStoreNames.contains(STORE_CUSTOM)) {
        db.createObjectStore(STORE_CUSTOM, { keyPath: 'id' });
      }
      if (!db.objectStoreNames.contains(STORE_OVERRIDES)) {
        db.createObjectStore(STORE_OVERRIDES, { keyPath: 'id' });
      }
      if (!db.objectStoreNames.contains(STORE_META)) {
        db.createObjectStore(STORE_META, { keyPath: 'key' });
      }
    };
    req.onsuccess = () => resolve(req.result);
    req.onerror = () => reject(req.error);
  });
  return _dbPromise;
}

function txPromise(storeName, mode, fn) {
  return openDB().then((db) => new Promise((resolve, reject) => {
    const tx = db.transaction(storeName, mode);
    const store = tx.objectStore(storeName);
    const req = fn(store);
    tx.oncomplete = () => resolve(req ? req.result : undefined);
    tx.onerror = () => reject(tx.error || (req && req.error));
    tx.onabort = () => reject(tx.error);
  }));
}

export async function getAllCustomCans() {
  return (await txPromise(STORE_CUSTOM, 'readonly', (s) => s.getAll())) || [];
}

export async function saveCustomCan(can) {
  const record = { ...can, updated_at: new Date().toISOString(), isCustom: true };
  await txPromise(STORE_CUSTOM, 'readwrite', (s) => s.put(record));
  return record;
}

export async function deleteCustomCan(id) {
  await txPromise(STORE_CUSTOM, 'readwrite', (s) => s.delete(id));
}

export async function getAllOverrides() {
  return (await txPromise(STORE_OVERRIDES, 'readonly', (s) => s.getAll())) || [];
}

export async function saveOverride(override) {
  const record = { ...override, updated_at: new Date().toISOString() };
  await txPromise(STORE_OVERRIDES, 'readwrite', (s) => s.put(record));
  return record;
}

export async function deleteOverride(id) {
  await txPromise(STORE_OVERRIDES, 'readwrite', (s) => s.delete(id));
}

export async function getMeta(key) {
  const row = await txPromise(STORE_META, 'readonly', (s) => s.get(key));
  return row ? row.value : null;
}

export async function setMeta(key, value) {
  await txPromise(STORE_META, 'readwrite', (s) => s.put({ key, value }));
}

export async function exportLocalBundle() {
  const [customCans, overrides] = await Promise.all([getAllCustomCans(), getAllOverrides()]);
  return {
    schema: 'mis-latas-backup-v1',
    exported_at: new Date().toISOString(),
    custom_cans: customCans,
    overrides,
  };
}

export async function importLocalBundle(bundle) {
  if (!bundle || typeof bundle !== 'object') {
    throw new Error('El fichero JSON no tiene un formato válido.');
  }
  const customList = Array.isArray(bundle.custom_cans) ? bundle.custom_cans : [];
  const overrideList = Array.isArray(bundle.overrides) ? bundle.overrides : [];
  let addedCustom = 0;
  let updatedOverrides = 0;

  const existingCustom = new Map((await getAllCustomCans()).map((c) => [c.id, c]));
  for (const c of customList) {
    if (!c || !c.id) continue;
    const prev = existingCustom.get(c.id);
    if (!prev || (c.updated_at && (!prev.updated_at || c.updated_at > prev.updated_at))) {
      await txPromise(STORE_CUSTOM, 'readwrite', (s) => s.put(c));
      addedCustom++;
    }
  }

  const existingOv = new Map((await getAllOverrides()).map((o) => [o.id, o]));
  for (const o of overrideList) {
    if (!o || !o.id) continue;
    const prev = existingOv.get(o.id);
    if (!prev || (o.updated_at && (!prev.updated_at || o.updated_at > prev.updated_at))) {
      await txPromise(STORE_OVERRIDES, 'readwrite', (s) => s.put(o));
      updatedOverrides++;
    }
  }
  return { addedCustom, updatedOverrides };
}
