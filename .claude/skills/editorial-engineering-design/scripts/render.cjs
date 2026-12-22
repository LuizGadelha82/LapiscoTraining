#!/usr/bin/env node
// Renderiza e audita um carrossel HTML.
// Uso: node render.cjs <carrossel.html> [pasta-de-saida]
// Requer Playwright com Chromium (npm i playwright && npx playwright install chromium).
const fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
let chromium;
try { ({ chromium } = require('playwright')); }
catch {
  try { ({ chromium } = require(require.resolve('playwright', { paths: [process.cwd()] }))); }
  catch { console.error('Playwright não encontrado. Rode: npm i playwright && npx playwright install chromium'); process.exit(1); }
}

const LIM = { corpoMin: 30, margem: 72, palavras: 45, cores: 3 };
const [, , entrada, saidaArg] = process.argv;
if (!entrada) { console.error('Uso: node render.cjs <carrossel.html> [pasta-de-saida]'); process.exit(1); }
const html = path.resolve(entrada), saida = path.resolve(saidaArg || 'saida');
fs.mkdirSync(saida, { recursive: true });
// Evita que slides de uma versão anterior mais longa fiquem na pasta.
for (const f of fs.readdirSync(saida)) if (/^slide-\d+\.png$/.test(f)) fs.unlinkSync(path.join(saida, f));

// Executada na página: mede os textos e estilos de um slide.
function medir(slide) {
  const base = slide.getBoundingClientRect();
  const visivel = (e) => { const s = getComputedStyle(e); return s.display !== 'none' && s.visibility !== 'hidden' && +s.opacity > 0; };
  const cor = (v) => { const m = /rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?/.exec(v || ''); return m && (m[4] === undefined || +m[4] > 0) ? [+m[1], +m[2], +m[3], m[4] === undefined ? 1 : +m[4]] : null; };
  const textos = [], cores = [], enfeites = [], fontes = [];
  for (const el of [slide, ...slide.querySelectorAll('*')]) {
    if (!visivel(el)) continue;
    const s = getComputedStyle(el), svg = el instanceof SVGElement;
    const nome = el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (el.classList.length ? '.' + [...el.classList].join('.') : '');
    const proprio = [...el.childNodes].filter((n) => n.nodeType === 3 && n.textContent.trim());
    if (svg) {
      if (!['svg', 'g', 'defs'].includes(el.tagName) && !el.closest('defs')) {
        if (!/^(text|tspan)$/.test(el.tagName) || proprio.length) { cores.push(cor(s.fill)); }
        if (s.stroke !== 'none') cores.push(cor(s.stroke));
      }
    } else {
      cores.push(cor(s.backgroundColor));
      if (proprio.length) cores.push(cor(s.color));
      for (const l of ['Top', 'Right', 'Bottom', 'Left']) if (parseFloat(s['border' + l + 'Width'])) cores.push(cor(s['border' + l + 'Color']));
      if (/gradient/.test(s.backgroundImage)) enfeites.push('gradiente em ' + nome);
      if (s.boxShadow !== 'none') enfeites.push('sombra em ' + nome);
      if (s.backdropFilter && s.backdropFilter !== 'none') enfeites.push('vidro fosco em ' + nome);
      if (parseFloat(s.borderTopLeftRadius) >= 8 && !/%/.test(s.borderTopLeftRadius)) enfeites.push('canto arredondado em ' + nome);
    }
    if (s.textShadow !== 'none' && proprio.length) enfeites.push('sombra de texto em ' + nome);
    if (/^(linearGradient|radialGradient)$/.test(el.tagName)) enfeites.push('gradiente SVG em ' + nome);
    if (!proprio.length || el.closest('[data-arte],style,script,title,desc')) continue;
    // Une as linhas de todos os nós de texto do próprio elemento.
    const caixas = [];
    for (const n of proprio) { const r = document.createRange(); r.selectNodeContents(n); caixas.push(...[...r.getClientRects()].filter((c) => c.width > 1 && c.height > 1)); }
    if (!caixas.length) continue;
    const x = Math.min(...caixas.map((c) => c.left)) - base.left, y = Math.min(...caixas.map((c) => c.top)) - base.top;
    const d = Math.max(...caixas.map((c) => c.right)) - base.left, b = Math.max(...caixas.map((c) => c.bottom)) - base.top;
    let escala = 1;
    if (svg && el.getScreenCTM) { const m = el.getScreenCTM(); if (m) escala = Math.hypot(m.a, m.b); }
    let opacidade = 1; for (let e = el; e && e !== slide.parentElement; e = e.parentElement) opacidade *= +getComputedStyle(e).opacity;
    const c = cor(svg ? s.fill : s.color) || [0, 0, 0, 0];
    const alfa = c[3] * opacidade * (svg ? +s.fillOpacity : 1);
    fontes.push(s.fontFamily.split(',')[0].replace(/["']/g, '').trim());
    textos.push({ t: proprio.map((n) => n.textContent.trim()).join(' ').replace(/\s+/g, ' '), px: parseFloat(s.fontSize) * escala, peso: +s.fontWeight || 400,
      x, y, d, b, cor: c.slice(0, 3), alfa, linhas: caixas.map((k) => [k.left - base.left, k.top - base.top, k.right - base.left, k.bottom - base.top]),
      indice: /^(sub|sup)$/i.test(el.tagName) || (el.tagName === 'tspan' && parseFloat(s.fontSize) < parseFloat(getComputedStyle(el.parentElement).fontSize)) });
  }
  const palavras = textos.reduce((n, k) => n + k.t.split(/\s+/).filter((p) => /[\p{L}\d]/u.test(p)).length, 0);
  return { largura: base.width, altura: base.height, textos, cores: cores.filter(Boolean).map((c) => c.slice(0, 3)), enfeites: [...new Set(enfeites)], fontes: [...new Set(fontes)], palavras,
    imagens: [...slide.querySelectorAll('img')].map((i) => ({ src: i.getAttribute('src'), ok: i.naturalWidth > 0, ampliacao: i.naturalWidth ? (getComputedStyle(i).objectFit === 'contain' ? Math.min : Math.max)(i.clientWidth / i.naturalWidth, i.clientHeight / i.naturalHeight) : 0 })) };
}

// Executada na página: contraste de cada texto contra os pixels que ficam atrás dele.
async function contrastes({ png, textos }) {
  const img = new Image(); img.src = 'data:image/png;base64,' + png; await img.decode();
  const cv = document.createElement('canvas'); cv.width = img.width; cv.height = img.height;
  const cx = cv.getContext('2d', { willReadFrequently: true }); cx.drawImage(img, 0, 0);
  const lum = (c) => { const [r, g, b] = c.map((v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  return textos.map((t) => {
    const v = [];
    for (const [x0, y0, x1, y1] of t.linhas) {
      const x = Math.max(0, Math.floor(x0)), y = Math.max(0, Math.floor(y0)), w = Math.min(cv.width, x1) - x | 0, h = Math.min(cv.height, y1) - y | 0;
      if (w < 1 || h < 1) continue;
      const p = cx.getImageData(x, y, w, h).data, passo = Math.max(1, Math.floor(w * h / 4000));
      for (let i = 0; i < w * h; i += passo) {
        const f = [p[i * 4], p[i * 4 + 1], p[i * 4 + 2]], k = t.cor.map((c, j) => c * t.alfa + f[j] * (1 - t.alfa));
        const a = lum(k), b = lum(f); v.push((Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05));
      }
    }
    v.sort((a, b) => a - b);
    return v.length ? v[Math.floor(v.length * 0.1)] : null; // 10% piores pixels
  });
}

(async () => {
  const nav = await chromium.launch();
  const pg = await nav.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  const erros = [], avisos = [];
  pg.on('requestfailed', (r) => avisos.push('Recurso não carregou: ' + r.url().slice(0, 140)));
  await pg.goto(pathToFileURL(html).href, { waitUntil: 'networkidle' });
  await pg.evaluate(() => document.fonts.ready);
  const slides = await pg.$$('section.slide');
  if (!slides.length) { console.error('Nenhum <section class="slide"> encontrado.'); await nav.close(); process.exit(1); }
  const carregadas = new Set(await pg.evaluate(() => [...document.fonts].filter((f) => f.status === 'loaded').map((f) => f.family.replace(/["']/g, ''))));

  const dados = [], pngs = [];
  for (let i = 0; i < slides.length; i++) {
    const buf = await slides[i].screenshot({ path: path.join(saida, `slide-${String(i + 1).padStart(2, '0')}.png`) });
    pngs.push(buf); dados.push(await slides[i].evaluate(medir));
  }
  // Segunda passada sem texto, para medir o fundo real.
  await pg.addStyleTag({ content: '*{color:transparent!important;text-shadow:none!important;-webkit-text-stroke-color:transparent!important}svg text,svg tspan{fill:transparent!important;stroke:transparent!important}' });
  const aux = await nav.newPage();
  for (let i = 0; i < slides.length; i++) {
    const png = (await slides[i].screenshot()).toString('base64');
    (await aux.evaluate(contrastes, { png, textos: dados[i].textos })).forEach((c, k) => { dados[i].textos[k].contraste = c; });
  }

  const paleta = []; const fontesUsadas = new Set();
  dados.forEach((s, i) => {
    const e = (m) => erros.push(`Slide ${i + 1}: ${m}`), a = (m) => avisos.push(`Slide ${i + 1}: ${m}`), c = (t) => `"${t.t.slice(0, 40)}"`;
    if (Math.round(s.largura) !== 1080 || Math.round(s.altura) !== 1350) e(`dimensão ${s.largura}×${s.altura}; esperado 1080×1350`);
    if (s.palavras > LIM.palavras) a(`${s.palavras} palavras (referência: até ${LIM.palavras})`);
    s.fontes.forEach((f) => fontesUsadas.add(f));
    s.enfeites.forEach((x) => a(x + ' — tem função?'));
    s.imagens.forEach((m) => { if (!m.ok) e(`imagem não carregou: ${m.src}`); else if (m.ampliacao > 1.05) a(`foto ampliada ${m.ampliacao.toFixed(1)}×: ${m.src}`); });
    s.textos.forEach((t, k) => {
      if (t.px < LIM.corpoMin && !t.indice) e(`${c(t)} com ${t.px.toFixed(0)} px (mínimo ${LIM.corpoMin})`);
      if (t.x < 0 || t.y < 0 || t.d > 1080 || t.b > 1350) e(`${c(t)} cortado pela borda`);
      else if (t.x < LIM.margem - 4 || t.d > 1080 - LIM.margem + 4 || t.y < LIM.margem - 16 || t.b > 1350 - LIM.margem + 16) a(`${c(t)} invade a margem de ${LIM.margem} px`);
      const grande = t.px >= 64 || (t.px >= 50 && t.peso >= 700), min = grande ? 3 : 4.5;
      if (t.contraste !== null && t.contraste < min) e(`${c(t)} contraste ${t.contraste.toFixed(1)}:1 (mínimo ${min}:1)`);
      if (/\p{Extended_Pictographic}/u.test(t.t.replace(/[©®™↔↕]/g, ''))) a(`emoji em ${c(t)}`);
      for (const o of s.textos.slice(k + 1)) {
        // Caixas de linha têm folga vertical; 18% de cada lado descartam falsos positivos.
        const cruza = t.linhas.some((p) => o.linhas.some((q) => {
          const pf = (p[3] - p[1]) * 0.18, qf = (q[3] - q[1]) * 0.18;
          return Math.min(p[2], q[2]) - Math.max(p[0], q[0]) > 4 && Math.min(p[3] - pf, q[3] - qf) - Math.max(p[1] + pf, q[1] + qf) > 4;
        }));
        if (cruza) a(`possível sobreposição: ${c(t)} e ${c(o)}`);
      }
    });
    s.cores.forEach((k) => { if (!paleta.some((p) => Math.hypot(...p.map((v, j) => v - k[j])) < 28)) paleta.push(k); });
  });
  const hex = paleta.map((p) => '#' + p.map((v) => Math.round(v).toString(16).padStart(2, '0')).join(''));
  if (hex.length > LIM.cores) avisos.push(`Paleta com ${hex.length} cores (${hex.join(', ')}); máximo ${LIM.cores}`);
  fontesUsadas.forEach((f) => { if (!carregadas.has(f)) avisos.push(`Fonte "${f}" não foi carregada como webfont; confirme se não caiu na fonte padrão`); });
  if (fontesUsadas.size > 2) avisos.push(`${fontesUsadas.size} famílias tipográficas (${[...fontesUsadas].join(', ')}); máximo 2`);
  // Repetição: maior texto no mesmo ponto em três slides seguidos.
  const topo = dados.map((s) => [...s.textos].sort((p, q) => q.px - p.px)[0]);
  for (let i = 2; i < topo.length; i++) {
    const [p, q, r] = [topo[i - 2], topo[i - 1], topo[i]];
    const igual = (m, n) => m && n && Math.abs(m.x - n.x) < 40 && Math.abs(m.y - n.y) < 60;
    if (igual(p, q) && igual(q, r)) avisos.push(`Slides ${i - 1} a ${i + 1}: título sempre na mesma posição; varie a composição`);
  }

  // Folha de contato: slides a 360 px, próximo do tamanho visto no celular.
  const col = Math.min(4, slides.length);
  await aux.setViewportSize({ width: col * 376 + 16, height: 800 });
  await aux.setContent(`<body style="margin:0;padding:16px;background:#8a8a8a;display:grid;grid-template-columns:repeat(${col},360px);gap:16px;width:max-content">${pngs.map((b) => `<img width=360 height=450 src="data:image/png;base64,${b.toString('base64')}">`).join('')}`);
  await aux.waitForFunction(() => [...document.images].every((i) => i.complete));
  await aux.screenshot({ path: path.join(saida, 'folha-de-contato.png'), fullPage: true });
  await nav.close();

  fs.writeFileSync(path.join(saida, 'auditoria.json'), JSON.stringify({ slides: slides.length, erros, avisos, cores: hex, fontes: [...fontesUsadas], palavras: dados.map((s) => s.palavras) }, null, 2));
  console.log(`${slides.length} slides em ${saida}`);
  console.log(`\nERROS (${erros.length})`); erros.forEach((x) => console.log('  ✗ ' + x));
  console.log(`\nAVISOS (${avisos.length})`); avisos.forEach((x) => console.log('  ! ' + x));
  console.log(`\nCores: ${hex.join(', ')} · Fontes: ${[...fontesUsadas].join(', ')}\nAuditoria mecânica apenas. Abra os PNGs e faça a crítica de references/revisao.md.`);
})().catch((e) => { console.error(e); process.exit(1); });
