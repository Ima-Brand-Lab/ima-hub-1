// Localiza bibliotecas ja presentes na maquina, sem instalar nada.
// Ordem: node_modules do projeto -> HUB_NODE_MODULES -> runtime que acompanha o Codex.
import { createRequire } from 'node:module';
import { existsSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { homedir } from 'node:os';
import { pathToFileURL } from 'node:url';

const raizes = [
  resolve('node_modules'),
  ...(process.env.HUB_NODE_MODULES ? process.env.HUB_NODE_MODULES.split(';') : []),
  join(homedir(), '.cache', 'codex-runtimes', 'codex-primary-runtime', 'dependencies', 'node', 'node_modules'),
];

export async function modulo(nome, { opcional = false } = {}) {
  for (const raiz of raizes) {
    if (!existsSync(join(raiz, nome, 'package.json'))) continue;
    const req = createRequire(join(raiz, '_.js'));
    const m = await import(pathToFileURL(req.resolve(nome)).href);
    return m.default ?? m;
  }
  if (opcional) return null;
  throw new Error(`Biblioteca "${nome}" nao encontrada. Defina HUB_NODE_MODULES ou instale no projeto (com autorizacao).`);
}

export function argumentos(argv = process.argv.slice(2)) {
  const a = {};
  for (let i = 0; i < argv.length; i++) {
    if (!argv[i].startsWith('--')) continue;
    const k = argv[i].slice(2);
    a[k] = argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[++i] : true;
  }
  return a;
}

export const comoUrl = (v) => (/^(https?|file):/i.test(v) ? v : pathToFileURL(resolve(v)).href);

export async function navegador() {
  const { chromium } = await modulo('playwright');
  return chromium.launch({ channel: process.env.HUB_CANAL_NAVEGADOR || 'chrome', headless: true });
}

export async function estabilizar(page) {
  await page.evaluate(async () => {
    await document.fonts.ready;
    // forca o carregamento do que e preguicoso antes de capturar a pagina inteira
    document.querySelectorAll('img[loading="lazy"]').forEach((i) => { i.loading = 'eager'; });
    await Promise.all([...document.images].map((i) => i.decode().catch(() => {})));
  });
  await page.waitForTimeout(250);
}
