// Compara a pagina implementada com a referencia aprovada, pixel a pixel.
// Uso: node comparar_visual.mjs --pagina <url|arquivo.html> --referencia ref.png --saida pasta
//      [--largura 1440] [--limite 5] [--tolerancia 0.1]
// Saida: captura.png, diferenca.png, comparacao.json. Codigo 1 se passar do limite (%).
// O numero orienta a correcao; nao substitui a revisao humana.
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { argumentos, comoUrl, estabilizar, modulo, navegador } from './comum.mjs';

const a = argumentos();
if (!a.pagina || !a.referencia || !a.saida) {
  console.error('Faltam --pagina, --referencia e --saida');
  process.exit(2);
}
const { PNG } = await modulo('pngjs');
const pixelmatch = await modulo('pixelmatch');
const ref = PNG.sync.read(readFileSync(a.referencia));
const largura = Number(a.largura || ref.width);
if (largura !== ref.width) {
  console.error(`A referencia tem ${ref.width}px; compare na mesma largura (recebido ${largura}).`);
  process.exit(2);
}
mkdirSync(a.saida, { recursive: true });

const browser = await navegador();
const page = await browser.newPage({ viewport: { width: largura, height: 900 }, reducedMotion: 'reduce', deviceScaleFactor: 1 });
await page.goto(comoUrl(a.pagina), { waitUntil: 'load' });
// captura sem animacoes e sem o que so aparece por interacao (marcar com data-fora-da-referencia)
await page.addStyleTag({ content: '*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}[data-fora-da-referencia]{display:none!important}' });
await estabilizar(page);
const buffer = await page.screenshot({ fullPage: true });
await browser.close();
writeFileSync(join(a.saida, 'captura.png'), buffer);
const cap = PNG.sync.read(buffer);

const altura = Math.max(ref.height, cap.height);
const completar = (img) => {
  const o = new PNG({ width: largura, height: altura });
  for (let i = 0; i < o.data.length; i += 4) o.data.set([255, 0, 255, 255], i); // magenta = area ausente
  PNG.bitblt(img, o, 0, 0, Math.min(img.width, largura), img.height, 0, 0);
  return o;
};
const r = completar(ref);
const c = completar(cap);
const dif = new PNG({ width: largura, height: altura });
const diferentes = pixelmatch(r.data, c.data, dif.data, largura, altura, { threshold: Number(a.tolerancia || 0.1) });
writeFileSync(join(a.saida, 'diferenca.png'), PNG.sync.write(dif));

const FAIXA = 100;
const faixas = [];
for (let y = 0; y < altura; y += FAIXA) {
  const h = Math.min(FAIXA, altura - y);
  const i = y * largura * 4;
  const f = h * largura * 4;
  const n = pixelmatch(r.data.subarray(i, i + f), c.data.subarray(i, i + f), null, largura, h, { threshold: Number(a.tolerancia || 0.1) });
  faixas.push({ y_inicio: y, y_fim: y + h, percentual: +((100 * n) / (largura * h)).toFixed(2) });
}
const percentual = +((100 * diferentes) / (largura * altura)).toFixed(3);
const limite = Number(a.limite || 5);
const resultado = {
  referencia: [ref.width, ref.height], captura: [cap.width, cap.height],
  diferenca_de_altura_px: cap.height - ref.height, pixels_diferentes: diferentes,
  percentual_diferente: percentual, limite_percentual: limite, dentro_do_limite: percentual <= limite,
  piores_faixas: [...faixas].sort((x, y) => y.percentual - x.percentual).slice(0, 5),
};
writeFileSync(join(a.saida, 'comparacao.json'), JSON.stringify(resultado, null, 1));
console.log(JSON.stringify(resultado));
process.exit(resultado.dentro_do_limite ? 0 : 1);
