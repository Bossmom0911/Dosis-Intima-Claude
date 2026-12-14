// Panel operativo: prioridades, piezas, aprobaciones y Olga (filas guardadas en el panel).
(function () {
  const TZ = 'America/Santo_Domingo';
  const hoyISO = () => new Intl.DateTimeFormat('en-CA', { timeZone: TZ }).format(new Date());
  const fechaLarga = (iso) => {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(String(iso || ''))) return String(iso || '');
    const [y, m, d] = iso.split('-').map(Number);
    return new Intl.DateTimeFormat('es-DO', { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'UTC' }).format(new Date(Date.UTC(y, m - 1, d)));
  };
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = String(text); return e; };
  const rows = (id) => { const g = dash.data(id); return g && g.status === 'ok' ? (g.data || []) : null; };
  const safeUrl = (u) => { u = String(u || ''); return (u.startsWith('/_blob/') || u.startsWith('https://')) ? u : ''; };
  const ESTADOS = [['ajustar', 'Por ajustar'], ['lista', 'Lista para aprobar'], ['aprobada', 'Aprobada'], ['publicada', 'Publicada']];
  const estadoTxt = (v) => (ESTADOS.find((e) => e[0] === v) || [v, v || 'Sin estado'])[1];
  window.diPanel = { hoyISO, fechaLarga };

  async function copiar(text, btn) {
    let ok = false;
    try { await navigator.clipboard.writeText(text); ok = true; } catch (e) { ok = false; }
    if (!ok) {
      const ta = document.createElement('textarea');
      ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
      btn.parentElement.appendChild(ta); ta.select();
      try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
      ta.remove();
    }
    btn.textContent = ok ? 'Copiado ✓' : 'Selecciona el texto y cópialo';
    setTimeout(() => { btn.textContent = 'Copiar'; }, 2000);
  }

  async function guardar(path, data, aviso) {
    try {
      const db = await claude.use('db');
      if (!db) throw new Error('sin db');
      await db.doc(path).update(data);
      if (aviso) aviso.textContent = 'Guardado ✓';
    } catch (e) {
      if (aviso) aviso.textContent = 'No se guardó. Inténtalo de nuevo.';
    }
  }

  function campo(label, text) {
    const t = String(text || '').trim();
    if (!t) return null;
    const box = el('div', 'di-field');
    const top = el('div', 'di-field-top');
    top.append(el('p', 'di-label', label));
    const b = el('button', 'di-copy', 'Copiar'); b.type = 'button';
    b.addEventListener('click', () => copiar(t, b));
    top.append(b);
    box.append(top, el('p', 'di-text', t));
    return box;
  }

  function tarjeta(p) {
    const c = el('article', 'di-pieza');
    const head = el('div', 'di-pieza-head');
    head.append(el('span', 'di-chip red-' + String(p.red || '').replace(/[^A-Za-z]/g, ''), p.red || '—'));
    if (p.formato) head.append(el('span', 'di-chip', p.formato));
    if (p.hora) head.append(el('span', 'di-chip', p.hora));
    head.append(el('span', 'di-estado e-' + String(p.estado || '').replace(/[^a-z]/g, ''), estadoTxt(p.estado)));
    c.append(head, el('h3', null, p.titulo || p.id));
    const meta = [p.pilar, p.proposito, p.palabra_clave ? 'Palabra clave: ' + p.palabra_clave : ''].filter(Boolean).join(' · ');
    if (meta) c.append(el('p', 'di-label', meta));

    const img = safeUrl(p.imagen), vid = safeUrl(p.video);
    if (vid) { const v = el('video', 'di-media'); v.controls = true; v.preload = 'metadata'; v.src = vid; c.append(v); }
    else if (img) { const i = el('img', 'di-media'); i.src = img; i.alt = p.titulo || 'Imagen de la pieza'; i.loading = 'lazy'; c.append(i); }
    else if (p.visual) c.append(el('p', 'di-media-ph', 'Visual: ' + p.visual));

    for (const f of [campo('Caption', p.caption), campo('Hashtags', p.hashtags), campo('Primer comentario', p.primer_comentario), campo('Texto en pantalla', p.texto_en_pantalla)]) if (f) c.append(f);
    if (p.pendiente) c.append(el('p', 'di-note', 'Falta: ' + p.pendiente));

    const row = el('div', 'di-row');
    const media = img || vid;
    if (media) { const a = el('a', 'di-copy', 'Abrir / descargar archivo'); a.href = media; a.target = '_blank'; a.rel = 'noopener'; row.append(a); }
    const sel = document.createElement('select'); sel.setAttribute('aria-label', 'Estado de la pieza');
    for (const [v, t] of ESTADOS) sel.append(new Option(t, v));
    sel.value = p.estado || 'ajustar';
    const aviso = el('span', 'di-label', '');
    sel.addEventListener('change', () => guardar(`data/panel/piezas/${p.id}`, { estado: sel.value, estado_cambiado: new Date().toISOString() }, aviso));
    row.append(el('span', 'di-label', 'Estado:'), sel, aviso);
    c.append(row);
    return c;
  }

  const orden = (a, b) => (String(a.fecha) + String(a.hora || '')).localeCompare(String(b.fecha) + String(b.hora || ''));

  dash.draw('hoy-fecha', (e) => { e.textContent = fechaLarga(hoyISO()); });

  dash.draw('prio-fecha', (e) => {
    const r = rows('dia');
    if (!r) { e.textContent = '—'; return; }
    const hoy = hoyISO();
    const d = r.filter((x) => String(x.fecha) <= hoy).sort((a, b) => String(b.fecha).localeCompare(String(a.fecha)))[0];
    e.textContent = d ? (d.fecha === hoy ? 'Para hoy.' : 'Las más recientes, del ' + fechaLarga(d.fecha) + '.') : 'Todavía no hay prioridades cargadas.';
  });

  dash.draw('prioridades', (ol) => {
    ol.replaceChildren();
    const r = rows('dia'); if (!r) return;
    const hoy = hoyISO();
    const d = r.filter((x) => String(x.fecha) <= hoy).sort((a, b) => String(b.fecha).localeCompare(String(a.fecha)))[0];
    if (!d) return;
    for (const k of [1, 2, 3]) {
      const t = d['p' + k]; if (!t) continue;
      const li = el('li', null, t);
      if (d['t' + k]) li.append(el('span', 'di-time', '· ' + d['t' + k]));
      ol.append(li);
    }
  });

  dash.draw('hoy-sub', (e) => {
    const r = rows('piezas');
    if (!r) { e.textContent = '—'; return; }
    const hoy = hoyISO();
    const pend = r.filter((p) => p.estado !== 'publicada');
    if (pend.some((p) => p.fecha === hoy)) { e.textContent = 'Lo de hoy, en orden de horario.'; return; }
    const prox = pend.filter((p) => String(p.fecha) > hoy).sort(orden)[0];
    e.textContent = prox ? 'Hoy no hay piezas. Lo próximo es del ' + fechaLarga(prox.fecha) + '.' : 'No hay piezas pendientes.';
  });

  dash.draw('piezas-hoy', (box) => {
    box.replaceChildren();
    const r = rows('piezas'); if (!r) return;
    const hoy = hoyISO();
    const pend = r.filter((p) => p.estado !== 'publicada');
    let dia = pend.some((p) => p.fecha === hoy) ? hoy : (pend.filter((p) => String(p.fecha) > hoy).sort(orden)[0] || {}).fecha;
    for (const p of pend.filter((x) => x.fecha === dia).sort(orden)) box.append(tarjeta(p));
  });

  dash.draw('piezas-semana', (box) => {
    box.replaceChildren();
    const r = rows('piezas'); if (!r) return;
    if (!r.length) { box.append(el('p', 'di-empty', 'Todavía no hay piezas cargadas.')); return; }
    const byDay = new Map();
    for (const p of r.slice().sort(orden)) { if (!byDay.has(p.fecha)) byDay.set(p.fecha, []); byDay.get(p.fecha).push(p); }
    for (const [f, ps] of byDay) {
      box.append(el('h3', 'di-day', fechaLarga(f)));
      const g = el('div', 'di-cards');
      for (const p of ps) g.append(tarjeta(p));
      box.append(g);
    }
  });

  dash.draw('aprobaciones', (box) => {
    box.replaceChildren();
    const r = rows('aprobaciones'); if (!r) return;
    const pend = r.filter((a) => (a.estado || 'pendiente') === 'pendiente').sort((a, b) => String(a.orden || a.id).localeCompare(String(b.orden || b.id)));
    if (!pend.length) { box.append(el('p', 'di-empty', 'No hay nada esperando tu aprobación.')); return; }
    for (const a of pend) {
      const c = el('div', 'di-ap');
      c.append(el('h3', null, a.pregunta || a.id));
      if (a.contexto) c.append(el('p', 'di-text', a.contexto));
      if (a.recomendacion) c.append(el('p', 'di-label', 'Recomendación del equipo: ' + a.recomendacion));
      const ta = document.createElement('textarea'); ta.placeholder = 'Tu respuesta o comentario (opcional)'; ta.setAttribute('aria-label', 'Tu respuesta');
      const aviso = el('span', 'di-label', '');
      const row = el('div', 'di-row');
      const si = el('button', 'di-btn', a.boton_si || 'Aprobar'); si.type = 'button';
      const no = el('button', 'di-btn2', a.boton_no || 'No, prefiero otra cosa'); no.type = 'button';
      si.addEventListener('click', () => guardar(`data/panel/aprobaciones/${a.id}`, { estado: 'aprobada', respuesta: ta.value, respondido: new Date().toISOString() }, aviso));
      no.addEventListener('click', () => guardar(`data/panel/aprobaciones/${a.id}`, { estado: 'rechazada', respuesta: ta.value, respondido: new Date().toISOString() }, aviso));
      row.append(si, no, aviso);
      c.append(ta, row);
      box.append(c);
    }
  });

  function olgaItem(o) {
    const d = el('div', 'di-olga-item');
    d.append(el('p', null, (o.fecha ? fechaLarga(o.fecha) + ' · ' : '') + (o.titulo || '')));
    if (o.detalle) d.append(el('p', 'di-label', o.detalle));
    if (o.impacto) d.append(el('p', 'di-label', 'Para nosotras: ' + o.impacto));
    const u = safeUrl(o.enlace);
    if (u) { const a = el('a', 'di-label', 'Ver publicación'); a.href = u; a.target = '_blank'; a.rel = 'noopener'; d.append(a); }
    return d;
  }
  const olgaDraw = (filtro, vacio, max) => (box) => {
    box.replaceChildren();
    const r = rows('olga'); if (!r) return;
    const xs = r.filter(filtro).sort((a, b) => String(b.fecha || '').localeCompare(String(a.fecha || '')));
    if (!xs.length) { box.append(el('p', 'di-empty', vacio)); return; }
    for (const o of xs.slice(0, max || 99)) box.append(olgaItem(o));
  };
  dash.draw('olga-hoy', olgaDraw(() => true, 'Sin novedades todavía.', 4));
  dash.draw('olga-novedades', olgaDraw((o) => o.tipo === 'novedad', 'Sin novedades de la suplidora todavía.'));
  dash.draw('olga-recos', olgaDraw((o) => o.tipo !== 'novedad', 'Sin oportunidades registradas todavía.'));
})();
