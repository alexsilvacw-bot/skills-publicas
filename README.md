# Skills públicas

Skills para estruturar brainstorms, pesquisas e prospecção B2B.

| Skill | Para que serve | Variantes |
| --- | --- | --- |
| [Brainstormy](docs/brainstormy.md) | A structured brainstorm with a confirmed brief, multiple lenses, and a practical deliverable. | Codex, Agents, and Claude Code |
| [Pesquisa Alex](skills/codex/pesquisa-alex/SKILL.md) | Estrutura pesquisas com perguntas decisivas, fontes rastreáveis e etapas de revisão. | Codex, Agents e Claude |
| [B2B Prospecting Planner (with Apollo)](skills/codex/prospeccao-b2b/README.md) | Plan account discovery, qualify companies and contacts, and prepare a list for outreach. | Codex |

## Instalação

Clone ou baixe este repositório. Copie a **pasta inteira** de cada skill, com
suas referências e scripts, para o diretório de skills do seu ambiente:

| Origem neste repositório | Destino local |
| --- | --- |
| [`skills/codex/`](skills/codex/) | `~/.codex/skills/` |
| [`skills/agents/`](skills/agents/) | `~/.agents/skills/` |
| [`skills/claude/`](skills/claude/) | `~/.claude/skills/` |

Para usar o fluxo completo da Pesquisa Alex, instale as seis pastas
`pesquisa-alex*` da mesma variante. Além da skill principal, elas incluem
`pesquisa-alex-discover`, `pesquisa-alex-add-items`,
`pesquisa-alex-add-fields`, `pesquisa-alex-deep` e `pesquisa-alex-report`.

Os validadores de resultados da Pesquisa Alex usam Python 3 e PyYAML.
Instale o PyYAML no ambiente Python que vai executar esses scripts
(`python3 -m pip install PyYAML`).
