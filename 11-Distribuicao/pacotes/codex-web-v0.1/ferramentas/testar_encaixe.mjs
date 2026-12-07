// Pega dois defeitos que passam por testes de estouro e por capturas olhadas de relance:
// (1) letra, acento ou numero cortado: compara cada titulo com e sem recorte;
// (2) elemento fixo cobrindo texto, link ou botao da primeira tela.
// Generalizado dos testes cortes.mjs e encaixe.mjs do site da IMA.
// Uso: node testar_encaixe.mjs --pagina <url|arquivo.html> [--saida pasta]
//      [--alvos "h1, h2, [data-conferir-corte]"] [--tamanhos 1440x900,1366x768,1024x768,390x844,360x740]
// Elementos fixos que cobrem de proposito: marcar com data-pode-cobrir. Codigo 1 se houver problema.
import { mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { argumentos, comoUrl, estabilizar, modulo, navegador } from './comum.mjs';

const a = argumentos();
if (!a.pagina) { console.error('Falta --pagina'); process.exit(2); }
const alvos = a.alvos || 'h1, h2, [data-conferir-corte]';
const tamanhos = String(a.tamanhos || '1920x1080,1440x900,1366x768,1280x720,1024x768,768x1024,390x844,360x740')
  .split(',').map((t) => t.split('x').map(Number));
const { PNG } = await modulo('pngjs');
const pixelmatch = await modulo('pixelmatch');
const browser = await navegador();
const problemas = [];
let conferidos = 0;

for (const [width, height] of tamanhos) {
  const page = await browser.newPage({ viewport: { width, height }, reducedMotion: 'reduce' });
  await page.goto(comoUrl(a.pagina), { waitUntil: 'load' });
  await estabilizar(page);

  const cobertos = await page.evaluate(() => {
    const cruza = (x, y) => Math.min(x.right, y.right) - Math.max(x.left, y.left) > 1 && Math.min(x.bottom, y.bottom) - Math.max(x.top, y.top) > 1;
    const visivel = (e) => e.checkVisibility({ opacityProperty: true, visibilityProperty: true });
    const fixos = [...document.querySelectorAll('body *')].filter((e) => getComputedStyle(e).position === 'fixed' && visivel(e) && !e.closest('[data-pode-cobrir]'));
    const saida = new Set();
    for (const f of fixos) {
      const r = f.getBoundingClientRect();
      if (!r.width || !r.height) continue;
      for (const c of document.querySelectorAll('a[href], button, input, select, textarea')) {
        if (!f.contains(c) && !c.contains(f) && visivel(c) && cruza(r, c.getBoundingClientRect())) saida.add(`elemento fixo cobre controle: ${(c.innerText || c.type || c.tagName).trim().slice(0, 40)}`);
      }
      const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      for (let n; (n = w.nextNode());) {
        const e = n.parentElement;
        if (!n.textContent.trim() || f.contains(e) || !visivel(e) || e.closest('[aria-hidden=true]')) continue;
        const g = document.createRange(); g.selectNodeContents(n);
        if ([...g.getClientRects()].some((x) => x.width > 2 && cruza(r, x))) saida.add(`elemento fixo cobre texto: ${n.textContent.trim().slice(0, 40)}`);
      }
    }
    return [...saida];
  });
  cobertos.forEach((m) => problemas.push(`${width}x${height}: ${m}`));

  await page.addStyleTag({ content: 'canvas,video,iframe,img{visibility:hidden!important}*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}' });
  const total = await page.locator(alvos).count();
  for (let i = 0; i < total; i++) {
    const el = page.locator(alvos).nth(i);
    if (!(await el.isVisible())) continue;
    await el.evaluate((e) => e.scrollIntoView({ block: 'center' }));
    const info = await el.evaluate((e) => {
      const b = e.getBoundingClientRect();
      const g = document.createRange(); g.selectNodeContents(e);
      const direita = Math.max(0, ...[...g.getClientRects()].map((x) => x.right));
      const x = Math.max(0, b.left - 40); const y = Math.max(0, b.top - 40);
      return { texto: e.innerText.trim().slice(0, 50), passa: Math.round(direita - document.documentElement.clientWidth),
        clip: { x, y, width: Math.min(innerWidth - x, b.width + 120), height: Math.min(innerHeight - y, b.height + 80) } };
    });
    if (info.clip.width < 2 || info.clip.height < 2) continue;
    const antes = PNG.sync.read(await page.screenshot({ clip: info.clip }));
    const solto = await page.addStyleTag({ content: `:is(${alvos}),:is(${alvos}) *{overflow:visible!important;clip-path:none!important;text-overflow:clip!important}` });
    const depois = PNG.sync.read(await page.screenshot({ clip: info.clip }));
    await solto.evaluate((s) => s.remove());
    const n = pixelmatch(antes.data, depois.data, null, antes.width, antes.height, { threshold: 0.2 });
    conferidos++;
    if (n > 12 || info.passa > 4) problemas.push(`${width}x${height}: corte em "${info.texto}" (${n} pixels; passa ${Math.max(0, info.passa)}px da tela)`);
  }
  await page.close();
}
await browser.close();
const resultado = { pagina: a.pagina, tamanhos: tamanhos.map((t) => t.join('x')), titulos_conferidos: conferidos, problemas };
if (a.saida) { mkdirSync(a.saida, { recursive: true }); writeFileSync(join(a.saida, 'encaixe.json'), JSON.stringify(resultado, null, 1)); }
console.log(JSON.stringify(resultado, null, 1));
process.exit(problemas.length ? 1 : 0);
