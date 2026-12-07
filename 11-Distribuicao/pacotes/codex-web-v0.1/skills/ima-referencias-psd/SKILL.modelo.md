---
name: ima-referencias-psd
description: Competência auxiliar. Usar quando a referência aprovada vier em PSD ou PSB e for preciso ler textos, fontes, cores e extrair fotos, logos e elementos originais. Não é o método de desenvolvimento.
---

# Ler um PSD como referência

O PSD aprovado diz **o que preservar** (identidade, conteúdo, decisões criativas, ativos). Ele não é uma especificação rígida de posições, principalmente no responsivo. O desenvolvimento segue a skill `ima-metodo-web`.

1. Trabalhar numa cópia fora do repositório; nunca salvar sobre o original.
2. Inventário: `python ferramentas/psd_inspecionar.py <copia.psd> referencias/inventario`
3. Imagem de referência: `python ferramentas/psd_exportar.py <copia.psd> referencias --referencia`
4. Ativos: `... --camada "Grupo/camada" --webp 82`. Efeitos, ajustes e mesclagens podem sair diferentes: exportar pelo Photoshop (cópia, sem fechar documentos abertos) e conferir.
5. **Cor:** usar os valores sRGB do inventário. Hexadecimal copiado do Photoshop em documento Adobe RGB sai errado na web.
6. Fontes: listar, confirmar licença **web** e obter o arquivo legítimo. Sem licença, propor substituta e pedir decisão.
7. Texto vira texto; formas simples viram CSS ou SVG; nunca entregar a página como imagem.
8. Registrar em `docs/SISTEMA-VISUAL.md` o que é fixo (marca, textos, fotos, hierarquia, tom) e o que é livre (grade, respiros, movimento, adaptação por largura).
