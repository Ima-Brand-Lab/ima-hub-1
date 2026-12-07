# Protótipo de índice e roteador de capacidades

Protótipo local e somente leitura sobre o Claude Skills Hub. O índice cruza o inventário instalado com o `SKILLS-REGISTRY.json` quando esse arquivo é informado.

## Uso

```powershell
python router_prototype.py index `
  --csv "<HUB>\07-Base-de-Conhecimento\Auditoria-2026-12-05\inventario-instalado.csv" `
  --registry "<HUB>\SKILLS-REGISTRY.json" `
  --out capability-index.json

python router_prototype.py route `
  --index capability-index.json `
  --request "criar uma landing page premium para a IMA" `
  --project IMA `
  --stage direction `
  --complexity N2 `
  --log router-usage.jsonl
```

O comando `index` lê o CSV e o registro mestre, quando informado, e escreve somente o arquivo de índice indicado em `--out`. Cada cartão preserva a evidência do inventário e acrescenta, quando há correspondência no registro, `registry_id`, `registry_copies`, `registry_variants` e `registry_activation`.
O comando `route` apenas lê o índice e imprime uma rota explicável.
Cada consulta acrescenta uma linha de metadados em `router-usage.jsonl`. O pedido completo não é gravado. O log usa uma impressão digital curta do pedido para detectar repetição sem copiar o texto.

O log local registra o horário UTC, projeto, etapa, complexidade, capacidades selecionadas e capacidades complementares previstas. Ele comprova consultas ao protótipo, não consultas ao Claude.

O protótipo não instala skills, não ativa plugins, não executa o Claude e não modifica o Hub.
