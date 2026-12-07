---
handoff_schema: 1
id_demanda: AAAA-MM-DD_cliente_demanda
projeto: nome
data: AAAA-MM-DDThh:mm
agente: (ex.: claude-code | codex | humano)
modelo: (id exato do modelo)
ambiente: (SO, máquina, pasta raiz relativa)
versao_handoff: 1
substitui: (arquivo anterior ou "nenhum")
dono_de_escrita: (quem edita; os demais só leem)
git_commit: (hash curto ou "sem-git")
git_branch: (nome ou "sem-git")
---

# Handoff — <demanda>

## 1. Objetivo
- Briefing (1–3 linhas): 
- Resultado esperado: 
- Escopo / fora do escopo: 
- Restrições (não gastar, não publicar, não tocar): 
- Critérios de conclusão: 

## 2. Decisões
Formato: `- [ROTULO] decisão — por quê — quem aprovou/quando`
- Aprovadas: 
- Preferências do Renzo: 
- Referências válidas: 
- Alterações solicitadas: 
- Rejeitadas (e por quê): 

## 3. Estado operacional
- Concluído: 
- Em andamento: 
- Pendências / dependências: 
- Testes realizados (comando → resultado): 

### Arquivos
Tabela `caminho-relativo | tipo (produzido/origem) | sha256 (primeiros 12) | versão`. O validador confere.

| caminho | tipo | sha256_12 | versão |
|---|---|---|---|

## 4. Aprendizados
- Tentativas e causas dos erros: 
- Funcionou: 
- Não funcionou: 
- Restrições descobertas: 

## 5. Capacidades utilizadas
- Skills (nome, versão/hash, motivo): 
- Ferramentas/MCPs/CLI: 
- Agentes e modelos (e por que esse modelo): 
- Necessário para retomar (instalar/autenticar): 

## 6. Continuidade
- **Próxima ação exata:** 
- Ler primeiro (ordem): 
- Comandos seguros: 
- Validações obrigatórias antes de agir: 
- Critérios de aceite: 
- Condições de interrupção (parar e perguntar ao Renzo se…): 

## 7. Registro de eficiência (só medições reais; estimativa marcada)
`plataforma | modelo | tentativas | tokens/créditos (medido|estimado|desconhecido) | tempo | resultado`

## 8. Não fazer
- 
