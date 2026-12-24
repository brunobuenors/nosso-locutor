// PresençaLocal — proxy Google Places API (New) Text Search.
// A chave vive SÓ no servidor (GOOGLE_MAPS_API_KEY nas Environment Variables
// da Vercel). Nunca é enviada ao navegador. Sem chave: 503 e o front cai
// no fallback OpenStreetMap atual, sem quebrar nada.
'use strict';

const FIELD_MASK = [
  'places.id',
  'places.displayName',
  'places.formattedAddress',
  'places.location',
  'places.rating',
  'places.userRatingCount',
  'places.nationalPhoneNumber',
  'places.websiteUri',
  'places.businessStatus',
  'places.types',
  'places.googleMapsUri',
  'places.regularOpeningHours',
].join(',');

// Rate limit simples por IP (best effort, por instância) contra abuso/custo.
const hits = new Map();
function rateLimited(ip) {
  const now = Date.now();
  const arr = (hits.get(ip) || []).filter((t) => now - t < 60000);
  arr.push(now);
  hits.set(ip, arr);
  if (hits.size > 5000) hits.clear();
  return arr.length > 30; // 30 buscas/min por IP
}

function num(v, min, max) {
  const n = Number(v);
  if (!Number.isFinite(n)) return null;
  return Math.min(max, Math.max(min, n));
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'GET') {
    return res.status(405).json({ error: 'method_not_allowed' });
  }

  const key = process.env.GOOGLE_MAPS_API_KEY;
  if (!key) {
    return res.status(503).json({ error: 'places_not_configured' });
  }

  const ip = String(req.headers['x-forwarded-for'] || req.socket?.remoteAddress || 'unknown')
    .split(',')[0].trim();
  if (rateLimited(ip)) {
    return res.status(429).json({ error: 'rate_limited' });
  }

  const q = String((req.query && req.query.q) || '').trim().slice(0, 120);
  if (q.length < 2) {
    return res.status(400).json({ error: 'invalid_query' });
  }
  const lat = num(req.query.lat, -90, 90);
  const lng = num(req.query.lng, -180, 180);
  const radius = num(req.query.radius, 100, 50000) || 15000;
  const limit = Math.round(num(req.query.limit, 1, 20) || 20);

  const body = {
    textQuery: q,
    languageCode: 'pt-BR',
    regionCode: 'BR',
    maxResultCount: limit,
  };
  if (lat !== null && lng !== null) {
    body.locationBias = {
      circle: { center: { latitude: lat, longitude: lng }, radius },
    };
  }

  const ctrl = new AbortController();
  const timer = setTimeout(() => ctrl.abort(), 8000);
  let upstream;
  try {
    upstream = await fetch('https://places.googleapis.com/v1/places:searchText', {
      method: 'POST',
      signal: ctrl.signal,
      headers: {
        'Content-Type': 'application/json',
        'X-Goog-Api-Key': key,
        'X-Goog-FieldMask': FIELD_MASK,
      },
      body: JSON.stringify(body),
    });
  } catch (e) {
    clearTimeout(timer);
    const timeout = e && e.name === 'AbortError';
    return res.status(timeout ? 504 : 502).json({ error: timeout ? 'places_timeout' : 'places_unavailable' });
  }
  clearTimeout(timer);

  if (!upstream.ok) {
    // Não repassa corpo/erro do Google (pode conter detalhe da chave/projeto).
    return res.status(502).json({ error: 'places_upstream', status: upstream.status });
  }

  let data;
  try {
    data = await upstream.json();
  } catch (e) {
    return res.status(502).json({ error: 'places_bad_response' });
  }

  const places = (data.places || []).slice(0, 20).map((p) => ({
    id: p.id || '',
    name: (p.displayName && p.displayName.text) || '',
    address: p.formattedAddress || '',
    lat: p.location ? p.location.latitude : null,
    lng: p.location ? p.location.longitude : null,
    rating: typeof p.rating === 'number' ? p.rating : null,
    reviews: typeof p.userRatingCount === 'number' ? p.userRatingCount : null,
    phone: p.nationalPhoneNumber || '',
    site: p.websiteUri || '',
    status: p.businessStatus || '',
    types: Array.isArray(p.types) ? p.types.slice(0, 8) : [],
    mapsUri: p.googleMapsUri || '',
    hoursList: (p.regularOpeningHours && p.regularOpeningHours.weekdayDescriptions) || [],
    openNow: p.regularOpeningHours && typeof p.regularOpeningHours.openNow === 'boolean'
      ? p.regularOpeningHours.openNow : null,
  })).filter((p) => p.name && Number.isFinite(p.lat) && Number.isFinite(p.lng));

  return res.status(200).json({ source: 'google', places });
};
