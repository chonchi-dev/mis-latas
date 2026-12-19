// Lupa IA opcional con Gemini API (Interactions API · gemini-4-hydrogen) usando clave propia del usuario.
// Solo se carga dinámicamente si el usuario introduce su clave de Google AI Studio en Ajustes.

import { loadSettings } from './sync.js';

const GEMINI_MODEL = 'gemini-4-hydrogen';
let _sdkPromise = null;

async function getGenAI(apiKey) {
  if (!_sdkPromise) {
    _sdkPromise = import('https://esm.run/@google/genai');
  }
  const mod = await _sdkPromise;
  return new mod.GoogleGenAI({ apiKey });
}

function extractOutputText(interaction) {
  if (!interaction) return '';
  if (typeof interaction.output_text === 'string' && interaction.output_text) {
    return interaction.output_text;
  }
  if (Array.isArray(interaction.outputs)) {
    const parts = [];
    for (const o of interaction.outputs) {
      if (o && typeof o.text === 'string') parts.push(o.text);
    }
    if (parts.length) return parts.join('\n');
  }
  if (Array.isArray(interaction.steps)) {
    const parts = [];
    for (const st of interaction.steps) {
      const content = st.content || st.outputs || [];
      if (Array.isArray(content)) {
        for (const c of content) {
          if (c && typeof c.text === 'string') parts.push(c.text);
        }
      }
    }
    if (parts.length) return parts.join('\n');
  }
  return '';
}

export async function analyzeCanWithGemini(jpegDataUrl, catalogSummary) {
  const { geminiKey } = loadSettings();
  const key = (geminiKey || '').trim();
  if (!key) {
    throw new Error('Añade tu clave gratuita de Google AI Studio en la pestaña Ajustes.');
  }
  const base64 = jpegDataUrl.split(',')[1];
  const ai = await getGenAI(key);

  const prompt = [
    'Eres un experto coleccionista de latas y botellines de bebidas (sobre todo Coca-Cola, Fanta y ediciones especiales).',
    'Analiza la lata/botellín de la foto prestando atención a CUALQUIER microdetalle: marca, sabor, edición especial, logo antiguo vs nuevo, idioma/alfabeto exacto, capacidad (ml o fl oz), si pone "zero azúcar / zero cukru / 59p / multipack can / sin cafeína", etc.',
    'Compárala con la siguiente lista de candidatas de mi colección actual (si alguna se parece mucho, indícame su ID y si es EXACTAMENTE la misma o si cambia algún detalle):',
    catalogSummary,
    'Responde en español claro, directo y en máximo 5 líneas: 1) Veredicto (YA LA TIENES / PARECE NUEVA / DUDA POR DETALLE), 2) Qué lata es la foto, 3) Diferencia clave frente a la más parecida de la lista.',
  ].join('\n\n');

  const interaction = await ai.interactions.create({
    model: GEMINI_MODEL,
    store: false,
    input: [
      { type: 'text', text: prompt },
      { type: 'image', data: base64, mime_type: 'image/jpeg' },
    ],
  });

  const text = extractOutputText(interaction).trim();
  if (!text) throw new Error('Gemini no devolvió texto legible.');
  return text;
}

export async function autofillCanMetadataWithGemini(jpegDataUrl) {
  const { geminiKey } = loadSettings();
  const key = (geminiKey || '').trim();
  if (!key) {
    throw new Error('Añade tu clave gratuita de Google AI Studio en la pestaña Ajustes.');
  }
  const base64 = jpegDataUrl.split(',')[1];
  const ai = await getGenAI(key);

  const prompt = [
    'Lee la lata o botellín de la foto y devuelve ÚNICAMENTE un objeto JSON válido (sin markdown, sin ```), con estas claves:',
    '{"brand": "", "name": "", "variant": "", "edition": "", "format_type": "lata|botellin", "container": "", "volume_ml": 330, "country_lang": "", "colors": [], "distinguishing_details": ""}',
    'Para "colors" usa solo valores de: rojo, naranja, amarillo, verde, azul, morado, rosa, negro, dorado, plata, blanco.',
    'Para "container" usa una de: Lata estándar (330 ml), Lata sleek/alta, Lata slim (250 ml), Lata mini, Lata 355 ml (12 fl oz), Lata grande (500 ml), Botellín aluminio, Botellín cristal.',
  ].join('\n');

  const interaction = await ai.interactions.create({
    model: GEMINI_MODEL,
    store: false,
    input: [
      { type: 'text', text: prompt },
      { type: 'image', data: base64, mime_type: 'image/jpeg' },
    ],
  });

  const raw = extractOutputText(interaction).trim().replace(/^```json\s*/i, '').replace(/```$/i, '').trim();
  return JSON.parse(raw);
}
