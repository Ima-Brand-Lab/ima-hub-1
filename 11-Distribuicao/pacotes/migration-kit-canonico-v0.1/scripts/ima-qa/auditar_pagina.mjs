// Auditoria funcional: responsividade, erros, acessibilidade (axe), SEO basico,
// rasterizacao do layout, hosts externos antes de qualquer consentimento e etiquetas duplicadas.
// Uso: node auditar_pagina.mjs --pagina <url|arquivo.html> --saida pasta [--larguras 360,390,768,1024,1440]
// Codigo 1 se houver impeditivo.
import { mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { argumentos, comoUrl, estabilizar, modulo, navegador } from './comum.mjs';

const a = argumentos();
if (!a.pagina || !a.saida) { console.error('Faltam --pagina e --saida'); process.exit(2); }
mkdirSync(a.saida, { recursive: true });
const larguras = String(a.larguras || '360,390,768,1024,1440').split(',').map(Number);
const url = comoUrl(a.pagina);
const axe = await modulo('axe-core', { opcional: true });
const browser = await navegador();
const rel = { pagina: a.pagina, larguras: [], impeditivos: [], avisos: [] };
const externos = new Set();
const etiquetas = [];

for (const largura of larguras) {
  const ctx = await browser.newContext({ viewport: { width: largura, height: 800 }, reducedMotion: 'reduce' });
  const page = await ctx.newPage();
  const erros = [];
  page.on('console', (m) => { if (m.type() === 'error') erros.push(m.text().slice(0, 300)); });
  page.on('pageerror', (e) => erros.push(String(e).slice(0, 300)));
  page.on('requestfailed', (r) => erros.push(`falha de carga: ${r.url().slice(0, 200)}`));
  page.on('request', (r) => {
    const u = new URL(r.url());
    if (!/^https?:$/.test(u.protocol)) return;
    if (u.origin !== new URL(url).origin) externos.add(u.host);
    if (largura === larguras[0] && /gtm\.js|gtag\/js|fbevents\.js|analytics\.js|tiktok.*events\.js|insight\.min\.js/.test(u.href)) etiquetas.push(u.href);
  });
  await page.goto(url, { waitUntil: 'load' });
  await estabilizar(page);
  const m = await page.evaluate(() => {
    const doc = document.documentElement;
    const area = doc.scrollWidth * doc.scrollHeight;
    const visivel = (el) => { const s = getComputedStyle(el); return s.display !== 'none' && s.visibility !== 'hidden'; };
    const grandes = [...document.querySelectorAll('body, body *')].filter((el) => {
      if (!visivel(el)) return false;
      const raster = el.tagName === 'IMG' || /url\(/.test(getComputedStyle(el).backgroundImage);
      const b = el.getBoundingClientRect();
      return raster && (b.width * b.height) / area > 0.6;
    }).map((el) => el.tagName.toLowerCase() + (el.className ? '.' + String(el.className).split(' ')[0] : ''));
    const estouro = [...document.querySelectorAll('body *')]
      .filter((el) => visivel(el) && el.getBoundingClientRect().right > doc.clientWidth + 1)
      .slice(0, 8).map((el) => el.tagName.toLowerCase() + (el.id ? '#' + el.id : ''));
    const alvos = [...document.querySelectorAll('a[href], button, input, select')].filter(visivel)
      .filter((el) => { const b = el.getBoundingClientRect(); return b.width && (b.width < 24 || b.height < 24); }).length;
    return {
      rolagem_horizontal: doc.scrollWidth > doc.clientWidth + 1, elementos_fora: estouro,
      imagens_sem_alt: [...document.images].filter((i) => !i.hasAttribute('alt')).length,
      // o navegador pode unir pedidos iguais: contar tambem as marcacoes no DOM
      etiquetas_no_html: [...document.scripts].map((x) => x.src)
        .filter((u) => /gtm\.js|gtag\/js|fbevents\.js|analytics\.js|tiktok.*events\.js|insight\.min\.js/.test(u)),
      raster_cobrindo_a_pagina: grandes, caracteres_de_texto: document.body.innerText.trim().length,
      alvos_menores_que_24px: alvos,
      seo: {
        lang: doc.lang || null, title: document.title || null,
        description: document.querySelector('meta[name="description"]')?.content || null,
        viewport: !!document.querySelector('meta[name="viewport"]'),
        h1: document.querySelectorAll('h1').length,
        canonical: document.querySelector('link[rel="canonical"]')?.href || null,
        og_image: !!document.querySelector('meta[property="og:image"]'),
        dados_estruturados: document.querySelectorAll('script[type="application/ld+json"]').length,
      },
    };
  });
  await page.screenshot({ path: join(a.saida, `tela-${largura}.png`), fullPage: true });
  let violacoes = null;
  if (axe) {
    await page.addScriptTag({ content: axe.source });
    violacoes = await page.evaluate(async () => (await window.axe.run()).violations.map((v) => ({ id: v.id, impacto: v.impact, elementos: v.nodes.length })));
  }
  rel.larguras.push({ largura, ...m, erros, axe: violacoes });
  const dobradas = m.etiquetas_no_html.filter((e, i) => m.etiquetas_no_html.indexOf(e) !== i);
  if (dobradas.length) rel.impeditivos.push(`etiqueta inserida mais de uma vez no HTML: ${[...new Set(dobradas)].join(', ')}`);
  if (m.rolagem_horizontal) rel.impeditivos.push(`${largura}px: rolagem horizontal (${m.elementos_fora.join(', ')})`);
  if (erros.length) rel.impeditivos.push(`${largura}px: ${erros.length} erro(s) de console ou carga`);
  if (m.imagens_sem_alt) rel.impeditivos.push(`${largura}px: ${m.imagens_sem_alt} imagem(ns) sem alt`);
  if (m.raster_cobrindo_a_pagina.length) rel.impeditivos.push(`${largura}px: possivel layout rasterizado (${m.raster_cobrindo_a_pagina.join(', ')})`);
  for (const v of violacoes || []) if (['serious', 'critical'].includes(v.impacto)) rel.impeditivos.push(`${largura}px: acessibilidade ${v.id} (${v.impacto}, ${v.elementos})`);
  if (m.alvos_menores_que_24px) rel.avisos.push(`${largura}px: ${m.alvos_menores_que_24px} alvo(s) de toque menor(es) que 24px`);
  await ctx.close();
}
await browser.close();
const s = rel.larguras[0].seo;
for (const [k, v] of Object.entries(s)) if (!v) rel.avisos.push(`SEO: ${k} ausente`);
if (s.h1 > 1) rel.avisos.push(`SEO: ${s.h1} elementos h1`);
if (!axe) rel.avisos.push('axe-core nao encontrado: acessibilidade automatica NAO verificada');
rel.hosts_externos_sem_interacao = [...externos];
rel.etiquetas_carregadas_sem_interacao = etiquetas;
const repetidas = etiquetas.filter((e, i) => etiquetas.indexOf(e) !== i);
if (repetidas.length) rel.impeditivos.push(`etiqueta carregada mais de uma vez: ${[...new Set(repetidas)].join(', ')}`);
if (etiquetas.length) rel.avisos.push('Etiquetas carregam antes de qualquer interacao: conferir a regra de consentimento do projeto');
rel.impeditivos = [...new Set(rel.impeditivos)];
writeFileSync(join(a.saida, 'auditoria.json'), JSON.stringify(rel, null, 1));
console.log(JSON.stringify({ impeditivos: rel.impeditivos, avisos: rel.avisos }, null, 1));
process.exit(rel.impeditivos.length ? 1 : 0);
