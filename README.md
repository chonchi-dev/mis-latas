# Mis Latas — Catálogo e Identificador Visual Offline para iPhone

App web instalable (**PWA**) diseñada para llevar tu colección completa de latas y botellines en el iPhone, **100 % offline**, con buscador instantáneo, filtros por marca/color/país/formato y escáner por foto con comparador lado a lado.

## Contenido inicial inventariado
- **128 modelos únicos** (**135 unidades físicas** contando repetidas verificadas).
- Recortes individuales optimizados en `images/cans/` (**5,10 MB** en total, ~41 KB/lata) para precarga instantánea en iOS Safari.
- Huella visual **`CanFingerprint v1`** (356 floats OKLab cilíndricos + histogramas zonales + gradientes Sobel) idéntica en Python y JavaScript (**99,2 % Top-1 / 100 % Top-3** en pruebas con recortes y luz alterada).

---

## 1. Probarla ahora mismo en tu iPhone (Wi-Fi de casa)
1. Haz doble clic en `abrir_servidor_wifi.bat`.
2. Abre en **Safari** en tu iPhone la dirección `http://<IP>:8080` que aparece en la ventana.

> **Nota para instalarla como App offline definitiva en iOS:** Safari solo activa el modo offline (Service Worker) y la cámara en vivo sobre **HTTPS** (por ejemplo, en GitHub Pages gratis en 1 minuto).

## 2. Subirla gratis a GitHub Pages (App definitiva en el iPhone)
1. Crea un repositorio vacío llamado `mis-latas` en tu cuenta `chonchi-dev` en GitHub.
2. En esta carpeta ejecuta:
   ```powershell
   git remote add origin https://github.com/chonchi-dev/mis-latas.git
   git push -u origin main
   ```
3. En GitHub → **Settings → Pages → Branch: `main` / `/ (root)` → Save**.
4. En 1 minuto tendrás `https://chonchi-dev.github.io/mis-latas/`.
5. Ábrela en **Safari** en el iPhone → botón **Compartir** → **Añadir a pantalla de inicio**.
6. Ábrela una vez con Wi-Fi: las 128 fotos y el buscador quedarán guardados **sin conexión**.

## 3. Añadir latas nuevas desde el iPhone y copias de seguridad
- Todas las latas nuevas, fotos y cambios hechos desde el móvil se guardan al instante en **IndexedDB** del iPhone.
- **Copia rápida sin configurar nada:** pestaña **Copia → Exportar copia** (abre la hoja nativa de iOS para guardarla en iCloud, Google Drive, Archivos o enviártela por AirDrop).
- **Integrarla en el PC:**
  ```powershell
  python scripts\importar_copia_pc.py ruta\a\mis-latas-backup-YYYY-MM-DD.json
  ```
- **Sync automática en la nube (opcional):** pega un *Fine-Grained Token* de GitHub (permiso `Contents: Read & Write` sobre `chonchi-dev/mis-latas`) en la pestaña **Copia**.
- **Lupa IA opcional (Gemini):** pega una API key gratuita de Google AI Studio en **Copia** para que lea idioma exacto, ml y logos nuevos/antiguos con el botón **Verificar** o **Autorrellenar IA**.
