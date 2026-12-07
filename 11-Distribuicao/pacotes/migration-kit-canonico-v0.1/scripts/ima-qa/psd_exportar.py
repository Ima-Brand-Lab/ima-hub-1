"""Extrai referencia visual e assets de um PSD (somente leitura sobre o PSD).

Uso:
  python psd_exportar.py <arquivo.psd> <pasta> --referencia
  python psd_exportar.py <arquivo.psd> <pasta> --camada "01 Hero/foto" [--camada ...] [--webp 82]

--referencia usa a imagem composta gravada pelo proprio Photoshop dentro do PSD,
convertida para sRGB. Nao use como referencia um PNG exportado sem perfil de cor.
Camadas de texto (e grupos que contem texto) sao recusadas: texto vai como HTML.
Camadas com efeitos, ajustes ou mesclagens podem sair diferentes: nesses casos
exportar pelo Photoshop e conferir.
"""
import argparse
import json
import os
import re
import sys
import unicodedata

from psd_tools import PSDImage


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "camada"


def indexar(grupo, caminho, idx):
    for layer in grupo:
        p = caminho + [layer.name]
        idx.setdefault("/".join(p), []).append(layer)
        if layer.is_group():
            indexar(layer, p, idx)


def tem_texto(layer):
    return layer.kind == "type" or (layer.is_group() and any(tem_texto(c) for c in layer))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("psd")
    ap.add_argument("pasta")
    ap.add_argument("--referencia", action="store_true")
    ap.add_argument("--camada", action="append", default=[])
    ap.add_argument("--webp", type=int, help="grava tambem .webp com esta qualidade")
    a = ap.parse_args()
    os.makedirs(a.pasta, exist_ok=True)
    psd = PSDImage.open(a.psd)
    manifesto, falhas = [], []

    def gravar(img, nome, origem):
        destino = os.path.join(a.pasta, nome + ".png")
        n = 2
        while os.path.exists(destino):
            destino = os.path.join(a.pasta, f"{nome}-{n}.png")
            n += 1
        img.save(destino)
        item = {"arquivo": os.path.basename(destino), "origem": origem,
                "tamanho": list(img.size), "bytes": os.path.getsize(destino)}
        if a.webp:
            w = destino[:-4] + ".webp"
            img.save(w, "WEBP", quality=a.webp, method=6)
            item["webp"] = os.path.basename(w)
            item["webp_bytes"] = os.path.getsize(w)
        manifesto.append(item)

    if a.referencia:
        img = psd.topil()
        if img is None:
            falhas.append("PSD sem imagem composta: salvar com 'Maximizar compatibilidade' ou exportar no Photoshop.")
        else:
            gravar(img.convert("RGB"), "referencia", "composta do PSD")

    idx = {}
    indexar(psd, [], idx)
    for pedido in a.camada:
        for layer in idx.get(pedido, []):
            if tem_texto(layer):
                falhas.append(f"{pedido}: contem texto; reconstruir em HTML (nao rasterizar).")
                continue
            try:
                img = layer.composite() if layer.is_group() else (layer.topil() or layer.composite())
            except Exception as erro:  # dependencia opcional ou recurso nao suportado
                falhas.append(f"{pedido}: {type(erro).__name__}: {erro}. Exportar pelo Photoshop.")
                continue
            if img is None:
                falhas.append(f"{pedido}: sem pixels; exportar pelo Photoshop ou recriar em CSS.")
                continue
            gravar(img, slug(layer.name), pedido)
        if pedido not in idx:
            falhas.append(f"{pedido}: camada nao encontrada.")

    with open(os.path.join(a.pasta, "manifesto-assets.json"), "w", encoding="utf-8") as f:
        json.dump({"assets": manifesto, "falhas": falhas}, f, ensure_ascii=False, indent=1)
    print(json.dumps({"exportados": len(manifesto), "falhas": falhas}, ensure_ascii=False))
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
