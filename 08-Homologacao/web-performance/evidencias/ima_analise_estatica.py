import sys, gzip, re, collections
from pathlib import Path
root = Path(sys.argv[1])
files = [f for f in root.rglob('*') if f.is_file()]
by = collections.Counter(); n = collections.Counter(); gz = collections.Counter()
for f in files:
    e = f.suffix.lower(); by[e] += f.stat().st_size; n[e] += 1
    if e in ('.html', '.css', '.js', '.svg', '.json', '.xml'): gz[e] += len(gzip.compress(f.read_bytes(), 6))
print('total MB', round(sum(by.values())/1e6, 2), len(files))
for e, s in by.most_common(): print(f'{e:7} n={n[e]:4} {s/1024:9.0f} KB' + (f'  gzip={gz[e]/1024:.0f} KB' if e in gz else ''))
print('maiores:')
for f in sorted(files, key=lambda f: -f.stat().st_size)[:15]: print(f'  {f.stat().st_size/1024:7.0f} KB {f.relative_to(root).as_posix()}')
pages = [f for f in files if f.suffix == '.html']
c = collections.Counter()
for p in pages:
    t = p.read_text(encoding='utf-8', errors='replace')
    imgs = re.findall(r'<img\b[^>]*>', t)
    c['paginas'] += 1; c['img'] += len(imgs)
    c['img_lazy'] += sum('loading=' in i and 'lazy' in i for i in imgs)
    c['img_sem_dim'] += sum(' width=' not in i for i in imgs)
    c['img_srcset'] += sum('srcset' in i for i in imgs)
    c['script_src'] += len(re.findall(r'<script[^>]+src=', t))
    c['script_sem_defer'] += sum(not re.search(r'\b(defer|async)\b|type="module"', s) for s in re.findall(r'<script[^>]+src=[^>]*>', t))
    c['pagina_pede__fonts'] += '/_fonts/' in t
    c['pagina_google_fonts'] += 'fonts.googleapis' in t
    c['video'] += len(re.findall(r'<video\b', t))
    c['preload'] += t.count('rel="preload"')
print(dict(c))
ext = collections.Counter()
for f in files:
    if f.suffix in ('.html', '.css', '.js'):
        for h in re.findall(r'(?:src=|href=|url\()\s*["\']?https?://([^/"\')\s]+)', f.read_text(encoding='utf-8', errors='replace')): ext[h] += 1
print('hosts', ext.most_common(12))
ff = collections.Counter()
for f in root.rglob('*.css'):
    t = f.read_text(encoding='utf-8', errors='replace')
    ff['font-face'] += t.count('@font-face'); ff['font-display'] += t.count('font-display'); ff['content-visibility'] += t.count('content-visibility'); ff['reduced-motion'] += t.count('prefers-reduced-motion')
print(dict(ff))
js = ''.join(f.read_text(encoding='utf-8', errors='replace') for f in (root/'assets'/'js').glob('*.js'))
for k in ('IntersectionObserver','requestAnimationFrame','visibilitychange','debounce','setTimeout','fetch(','AbortSignal','AbortController','disabled','sendBeacon','addEventListener("scroll','addEventListener("resize'):
    print(k, js.count(k))
