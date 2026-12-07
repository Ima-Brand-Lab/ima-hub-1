"""Monta os pacotes e a proposta das mudancas remotion + web-design-guidelines. NAO aplica nada."""
import hashlib, json, os, zipfile
from pathlib import Path

HERE = Path(__file__).parent
HUB = HERE.parent
home = Path(os.environ["USERPROFILE"])
plugin = home / ".claude/plugins/synced/1c4dfae0-4d86-4808-a234-f6b01090f510_6ab9e795-3585-4a42-935b-83a3a5e8eb6d/c21dd3e3-2c37-4d53-a75a-a465de3f3f6e"
aya = Path(r"I:\Drives compartilhados\01.2026\CRIAÇÃO\AUREA\AYA\17tvpaue4zk AYA - LANDING PAGE\work\vendor\web_guidelines")


def digest(b):
    return hashlib.sha256(b).hexdigest()


def pack(dest, base, files):
    dest.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, f.relative_to(base).as_posix())
    Path(str(dest) + ".sha256").write_text(f"{digest(dest.read_bytes())}  {dest.name}\n", encoding="utf-8")
    return len(files)


# 1) conteudo que so o plugin remotion tem
personal = [p for d in (home / ".claude/skills").glob("remotion*") for p in d.rglob("*") if p.is_file()]
names = {p.name.lower() for p in personal}
hashes = {digest(p.read_bytes().replace(b"\r\n", b"\n")) for p in personal}
only = [p for p in (plugin / "skills").rglob("*") if p.is_file() and p.name.lower() not in names
        and digest(p.read_bytes().replace(b"\r\n", b"\n")) not in hashes]
rz = HERE / "remotion" / "so-no-plugin-remotion-4.0.528.zip"
n = pack(rz, plugin, only + [plugin / ".claude-plugin" / "plugin.json"])
uniq = sorted({p.name for p in only})

# settings proposto
cur = json.loads((home / ".claude/settings.json").read_text(encoding="utf-8-sig"))
new = dict(cur)
new["enabledPlugins"] = {**cur.get("enabledPlugins", {}), "remotion@inline": False, "remotion@synced": False}
(HERE / "remotion" / "settings.proposto.json").write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

(HERE / "remotion" / "PROPOSTA.md").write_text(f"""# Proposta: desligar o plugin `remotion` (4.0.528)

**Estado: preparada em 2026-12-05. NÃO aplicada.**

## Mudança exata
Em `%USERPROFILE%\\.claude\\settings.json`, dentro de `enabledPlugins`, acrescentar:
```json
"remotion@inline": false,
"remotion@synced": false
```
Arquivo completo resultante: `settings.proposto.json`.

## Efeito esperado
Deixam de carregar as 12 skills `remotion:*`. Continuam as skills pessoais `remotion-*` (4.0.547). Nada é desinstalado. Só este PC; sessões abertas não mudam.

## O que se perde (correção da análise anterior)
Nenhuma *skill* é exclusiva do plugin, mas há **arquivos de referência** que não existem nas pessoais (por nome nem por conteúdo): {', '.join('`' + u + '`' for u in uniq)}.
Na prática: o guia de narração com voz gerada (ElevenLabs, serviço pago) e parte da técnica de mapas explicativos MapTiler.
Cópia preservada em `{rz.name}` ({n} arquivos, com `.sha256`). Para usar, extrair fora do Hub ou religar o plugin.

## Teste
Sessão nova: não deve haver skills `remotion:`; as `remotion-*` sem dois-pontos devem aparecer.

## Reverter
Remover as duas chaves, ou restaurar a cópia que `aplicar` fizer antes da mudança.
""", encoding="utf-8")

# 2) web-design-guidelines 1.1.0
lock = json.loads((aya / "lock.json").read_text(encoding="utf-8"))
files = [aya / "SKILL.md", aya / "references" / "command.md", aya / "lock.json"]
assert digest(files[0].read_bytes()) == lock["sha256"], "SKILL.md difere do lock"
assert digest(files[1].read_bytes()) == lock["references/command.md"]["sha256"], "command.md difere do lock"
wz = HERE / "web-design-guidelines" / "web-design-guidelines-1.1.0.zip"
pack(wz, aya, files)

(HERE / "web-design-guidelines" / "PROPOSTA.md").write_text(f"""# Proposta: atualizar `web-design-guidelines` global de 1.0.0 para 1.1.0

**Estado: preparada em 2026-12-05. NÃO aplicada.**

## Mudança exata
Pasta `%USERPROFILE%\\.claude\\skills\\web-design-guidelines`:

| Arquivo | Hoje | Depois |
|---|---|---|
| `SKILL.md` | 1.0.0; baixa as regras de `main` no GitHub a cada uso (WebFetch) | 1.1.0; lê o arquivo local e manda não buscar na rede |
| `references/command.md` | não existe | regras fixadas no commit `434b7f9` |
| `lock.json` | não existe | procedência registrada |

## Conferências
| Item | Resultado |
|---|---|
| SHA-256 dos dois arquivos contra o `lock.json` da cópia | iguais |
| SHA-256 do `command.md` contra o declarado no `SKILL.md` | igual |
| Commit `434b7f91364665f2f733b310ec54809bf8f37937` existe no repositório oficial | sim (página consultada) |
| Licença | `web-interface-guidelines`: MIT. `agent-skills`: MIT citada só no README; a pasta da skill não tem LICENSE |
| `command.md` | sem links nem comandos de instalação/rede na busca feita |
| Comparação byte a byte com o arquivo oficial na internet | **pendente**: exige baixar `command.md` (cerca de 8 KB) de raw.githubusercontent.com; fazer antes de aplicar |

Observação: o `SKILL.md` traz uma seção "Updating the Guidelines" com comandos `gh`/`curl` para quem mantém a skill; só devem ser usados a pedido.

## Origem
Cópia obtida em 2026-12-04 numa pasta de trabalho de projeto de cliente (apenas lida). Pacote: `{wz.name}` com `.sha256`.

## Reverter
`aplicar` guarda a pasta atual antes; o backup `10-Arquivo/backups/instalacoes-globais-20261205-011207.zip` também a contém.
""", encoding="utf-8")


def sub(path, old, newtext):
    s = path.read_text(encoding="utf-8")
    assert old in s, old
    path.write_text(s.replace(old, newtext, 1), encoding="utf-8")


d = HERE / "divergencias" / "DIVERGENCIAS.md"
sub(d, "Conferido no catálogo: o plugin tem 12 skills e nenhuma existe só nele.",
    "Correção: nenhuma das 12 skills é exclusiva do plugin, mas há arquivos de referência que só ele tem (narração `voiceover.md` e parte da técnica MapTiler). Ver `../remotion/PROPOSTA.md`.")
sub(HUB / "CHANGELOG.md", "## 0.3.0", "## 0.3.1 — 2026-12-05\n- Propostas `remotion` e `web-design-guidelines` preparadas (não aplicadas). Corrigida a análise: o plugin `remotion` tem arquivos exclusivos.\n\n## 0.3.0")
print("so no plugin:", len(only), "arquivos;", uniq)
print("pacotes ok")
