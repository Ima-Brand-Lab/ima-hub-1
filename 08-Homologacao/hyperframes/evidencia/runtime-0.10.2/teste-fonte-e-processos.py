"""Teste local do HyperFrames 0.10.2 ja em cache: fonte local e processos que sobram no check. Sem download."""
import glob, os, shutil, subprocess, sys, time
from pathlib import Path

SP = Path(__file__).resolve().parent / "hfl"
REAL = Path(os.environ["USERPROFILE"])
LA = Path(os.environ["LOCALAPPDATA"])
CLI = LA / "npm-cache/_npx/685f4bf2b09fe4e2/node_modules/hyperframes/bin/hyperframes.mjs"
CHROME = sorted(glob.glob(str(REAL / ".cache/hyperframes/chrome/chrome-headless-shell/*/*/chrome-headless-shell.exe")))[-1]
home, proj = SP / "home", SP / "video-fonte-local"
(home / ".hyperframes").mkdir(parents=True, exist_ok=True)
(home / "AppData/Local").mkdir(parents=True, exist_ok=True)
(home / ".hyperframes/config.json").write_text('{"telemetryEnabled": false}')
(proj / "assets").mkdir(parents=True, exist_ok=True)
for n in ("arial.ttf", "arialbd.ttf"):
    shutil.copyfile(Path(r"C:\Windows\Fonts") / n, proj / "assets" / n)
shutil.copyfile(LA / "npm-cache/_npx/685f4bf2b09fe4e2/node_modules/hyperframes/dist/vendor/npm/gsap@3.15.0/dist/gsap.min.js", proj / "assets/gsap.min.js")
src = Path(sys.argv[1]).read_text(encoding="utf-8")
face = ('@font-face { font-family: "MarcaLocal"; src: url("assets/arial.ttf"); font-weight: 400; }\n'
        '      @font-face { font-family: "MarcaLocal"; src: url("assets/arialbd.ttf"); font-weight: 700; }\n      * {')
src = src.replace("* {", face, 1).replace("font-family: Arial, sans-serif", 'font-family: "MarcaLocal"')
(proj / "index.html").write_text(src, encoding="utf-8")
(proj / "meta.json").write_text('{"id":"video-fonte-local","name":"video-fonte-local"}')
(proj / "hyperframes.json").write_text('{"paths":{"assets":"assets"}}')

env = {k: v for k, v in os.environ.items() if not any(s in k.upper() for s in ("ANTHROPIC", "CLAUDE", "OPENAI", "HEYGEN", "ELEVEN", "GEMINI", "GOOGLE", "TOKEN", "API_KEY", "SECRET"))}
env.update(USERPROFILE=str(home), HOME=str(home), LOCALAPPDATA=str(home / "AppData/Local"), HYPERFRAMES_BROWSER_PATH=CHROME,
           HYPERFRAMES_NO_TELEMETRY="1", DO_NOT_TRACK="1", HYPERFRAMES_SKIP_SKILLS="1", HYPERFRAMES_NO_AUTO_INSTALL="1",
           HYPERFRAMES_NO_UPDATE_CHECK="1", npm_config_offline="true",
           # corta a rede das buscas feitas pelo Node (proxy morto); o Chrome so abre arquivos locais
           NODE_USE_ENV_PROXY="1", HTTP_PROXY="http://127.0.0.1:9", HTTPS_PROXY="http://127.0.0.1:9", NO_PROXY="127.0.0.1,localhost")
env.pop("CI", None)
MARK = SP.parent.name


def procs():
    q = ("Get-CimInstance Win32_Process | ?{ $_.Name -match 'node|chrome-headless' -and ($_.CommandLine -match 'warmCheck|hyperframes') } | "
         "%{ '{0}|{1}|{2}' -f $_.ProcessId,$_.Name,($_.CommandLine -replace '\\s+',' ') }")
    out = subprocess.run(["powershell.exe", "-NoProfile", "-Command", q], capture_output=True, text=True, errors="replace").stdout.splitlines()
    return {l.split("|")[0]: l.split("|")[1] + (" warmCheck" if "warmCheck" in l else "") for l in out if l.count("|") >= 2}


def run(*a, extra=None):
    r = subprocess.run(["node", str(CLI), *a], cwd=proj, env=dict(env, **(extra or {})), capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=400)
    return r.returncode, r.stdout + r.stderr


def tally(rot, base):
    time.sleep(8)
    novos = {p: n for p, n in procs().items() if p not in base}
    print(f"{rot}: processos novos que ficaram: {len(novos)} {sorted(set(novos.values()))}")
    return novos


def matar(ps):
    for p in ps:
        subprocess.run(["taskkill", "/PID", p, "/F", "/T"], capture_output=True)


base = procs()
for rot, extra in (("check normal", None), ("check com CI=1", {"CI": "1"})):
    code, out = run("check", extra=extra)
    fl = [l for l in out.splitlines() if "font_resolution" in l or "Fetched" in l]
    print(rot, "saida", code, *fl[:3], sep="\n  ")
    sobras = tally(rot, base)
    matar(sobras)
    time.sleep(3)
code, out = run("render", "--quality", "draft", "-o", "out.mp4")
print("render saida", code, [l[:260] for l in out.splitlines() if "font_resolution" in l or "Fetched" in l or "rror" in l][:5])
matar(tally("render", base))
mp4 = proj / "out.mp4"
if mp4.is_file():
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.5", "-i", str(mp4), "-frames:v", "1", "-vf", "scale=360:640", str(SP / "quadro.png")])
    print(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,nb_frames", "-of", "compact", str(mp4)], capture_output=True, text=True).stdout.strip())
cache = home / ".cache/hyperframes/fonts"
print("arquivos no cache de fontes (familias baixadas):", sorted(p.name for p in cache.glob("*")) if cache.is_dir() else [])
