"""Teste de voz pt-BR. Uso (com o python de D:\\HOMOLOG_VOZ\\venv): rodar_teste.py baixar | gerar
Tudo fica em D:\\HOMOLOG_VOZ. 'baixar' usa a rede; 'gerar' nao consulta o Hugging Face."""
import os
import random
import sys
import time
from pathlib import Path

BASE = Path(r"D:\HOMOLOG_VOZ")
VOX_REV = "7936080b41163874f38610f46f438e2c0757f9fd"
VOX_DIR = BASE / "modelos" / "VoxCPM2"
os.environ["HF_HOME"] = str(BASE / "hf")
os.environ["MODELSCOPE_CACHE"] = str(BASE / "modelscope")
os.environ["SUPERTONIC_CACHE_DIR"] = str(BASE / "modelos" / "supertonic3")
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"


def baixar():
    from huggingface_hub import snapshot_download
    from supertonic import TTS

    snapshot_download("openbmb/VoxCPM2", revision=VOX_REV, local_dir=VOX_DIR)
    TTS(auto_download=True)
    print("Modelos em", BASE / "modelos")


def gerar():
    os.environ["HF_HUB_OFFLINE"] = "1"
    import soundfile as sf
    import torch
    from supertonic import TTS
    from voxcpm import VoxCPM

    frases = (Path(__file__).parent / "frases.txt").read_text(encoding="utf-8").split("\n")
    frases = [f.strip() for f in frases if f.strip()]
    ref = BASE / "referencia" / "voz.wav"
    saida = BASE / "saidas" / time.strftime("%Y%m%d-%H%M%S")
    saida.mkdir(parents=True)
    itens = []  # (motor, numero da frase, audio, taxa)

    st = TTS(auto_download=False)
    for voz in ("F1", "M1"):
        estilo = st.get_voice_style(voice_name=voz)
        for n, texto in enumerate(frases, 1):
            wav, _ = st.synthesize(texto, voice_style=estilo, lang="pt")
            itens.append((f"supertonic-{voz}", n, wav.squeeze(), st.sample_rate))
    del st

    vox = VoxCPM.from_pretrained(str(VOX_DIR), load_denoiser=False, optimize=False)
    modos = [("voxcpm2-padrao", {})]
    if ref.is_file():
        modos.append(("voxcpm2-clone", {"reference_wav_path": str(ref)}))
    else:
        print("Sem", ref, "- clonagem pulada.")
    for modo, extra in modos:
        for n, texto in enumerate(frases, 1):
            wav = vox.generate(text=texto, cfg_value=2.0, inference_timesteps=10, **extra)
            itens.append((modo, n, wav, vox.tts_model.sample_rate))
    print("Pico de memoria da placa (MiB):", torch.cuda.max_memory_allocated() // 2**20)

    # Nomes embaralhados para avaliacao as cegas; o gabarito fica a parte.
    random.shuffle(itens)
    gabarito = ["arquivo;motor;frase"]
    for i, (motor, n, wav, taxa) in enumerate(itens, 1):
        nome = f"audio-{i:02d}-frase{n}.wav"
        sf.write(saida / nome, wav, taxa)
        gabarito.append(f"{nome};{motor};{n}")
    (saida / "GABARITO-nao-abrir.csv").write_text("\n".join(gabarito), encoding="utf-8")
    print(len(itens), "audios em", saida)


if __name__ == "__main__":
    acoes = {"baixar": baixar, "gerar": gerar}
    if len(sys.argv) != 2 or sys.argv[1] not in acoes:
        sys.exit(__doc__)
    acoes[sys.argv[1]]()
