# Como iniciar um projeto novo no Codex

Pacote: `<HUB>\11-Distribuicao\pacotes\codex-web-v0.1`

**Não abra o Codex dentro do pacote nem dentro do Hub.** O pacote é o molde; cada projeto tem sua pasta, fora do Hub.

Precisa neste computador: Python, Chrome, Node, Codex. Para PSD: `psd-tools` e Pillow.

## 1. Simular (não grava nada)
No PowerShell, trocando o destino:
```powershell
python "<HUB>\11-Distribuicao\pacotes\codex-web-v0.1\instalar.py" --destino "D:\IMA_WEB\nome-do-projeto" --portar web-design-guidelines,ui-animation,emil-design-eng,frontend-design --craft-floor
```

## 2. Aplicar
```powershell
python "<HUB>\11-Distribuicao\pacotes\codex-web-v0.1\instalar.py" --destino "D:\IMA_WEB\nome-do-projeto" --portar web-design-guidelines,ui-animation,emil-design-eng,frontend-design --craft-floor --aplicar
```
Reserva (ver `SKILLS-E-RESERVA.md`): acrescentar os nomes em `--portar`, separados por vírgula. Pode rodar de novo depois; o que já existe não é sobrescrito.

## 3. Versionar (recomendado)
```powershell
git -C "D:\IMA_WEB\nome-do-projeto" init
```

## 4. Material do projeto
Criar a pasta `referencias` dentro do projeto e colocar nela o aprovado (PDF, imagens, textos, logos, fontes com licença). PSD e originais pesados vão em `originais` (o `.gitignore` já exclui).

## 5. Abrir no Codex
1. Abrir a **pasta do projeto** no Codex e marcá-la como confiável (sem isso, `.codex/` é ignorado).
2. Conferir em `/skills` se aparecem as `ima-*`.
3. Colar a primeira mensagem:

> Use $ima-continuidade. Leia AGENTS.md e docs/. Depois use $ima-metodo-web: leia o material de referencias/ como imagem, preencha docs/BRIEFING.md, REFERENCIAS.md e SISTEMA-VISUAL.md separando confirmado, inferido e pendente, e liste o que falta. Proponha um piloto só com o topo e uma dobra, em celular e desktop. Não publique, não instale nada e não gaste sem me perguntar. Pare para minha aprovação antes de multiplicar.

## 6. Rede e permissões
O modelo de configuração vem com rede desligada no ambiente do Codex e pede aprovação para o que sair disso. **Ainda não foi testado se as ferramentas (que abrem o Chrome) rodam dentro dessa proteção**: no primeiro uso, ler o pedido de aprovação antes de aceitar. `axe-core`, Lighthouse e Chrome DevTools MCP exigem instalação autorizada.

## 7. Ao encerrar cada sessão
`Use $ima-continuidade e registre o estado.`

## 8. Devolver o resultado ao Hub
Preencher `docs/RETORNO-AO-HUB.md` no projeto e copiar para `Claude Skills Hub\07-Base-de-Conhecimento\Submissoes\AAAA-MM-DD-projeto-piloto-codex.md`. Sem senhas, preços, dados pessoais nem conteúdo confidencial.
