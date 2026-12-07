# Cria o ambiente de teste em D:\HOMOLOG_VOZ. BAIXA cerca de 3,5 GB: rodar somente com autorizacao.
# 'Continue' porque o PowerShell 5.1 trata avisos do pip (stderr) como erro; cada passo confere o codigo de saida.
$ErrorActionPreference = 'Continue'
$base = 'D:\HOMOLOG_VOZ'
New-Item -ItemType Directory -Force "$base\pip-cache", "$base\tmp", "$base\referencia", "$base\saidas" | Out-Null
$env:PIP_CACHE_DIR = "$base\pip-cache"
$env:TEMP = "$base\tmp"; $env:TMP = "$base\tmp"
if (-not (Test-Path "$base\venv")) {
    py -3.13 -m venv "$base\venv"
    if ($LASTEXITCODE) { throw 'Falha ao criar o ambiente.' }
}
$py = "$base\venv\Scripts\python.exe"
& $py -m pip install torch==2.9.1+cu126 torchaudio==2.9.1+cu126 --index-url https://download.pytorch.org/whl/cu126
if ($LASTEXITCODE) { throw 'Falha ao instalar o PyTorch.' }
# O torch fica fixado nesta segunda etapa para o pip nao troca-lo por outra versao.
& $py -m pip install voxcpm==2.0.3 supertonic==1.3.1 torch==2.9.1+cu126 torchaudio==2.9.1+cu126 --extra-index-url https://download.pytorch.org/whl/cu126
if ($LASTEXITCODE) { throw 'Falha ao instalar os motores de voz.' }
& $py -m pip freeze | Out-File -Encoding utf8 "$base\pip-freeze.txt"
& $py -c "import torch; print('CUDA:', torch.cuda.is_available())"
