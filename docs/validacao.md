# Validação — 0.3.0, 26/11/2026

[Pacotes](../packages/0.3.0/README.md) · [Gemini](gemini.md) · [Fontes](knowledge-review-2026-11-26.md) · [Registros de respostas](evaluation-2026-11-26/README.md) · [Versão anterior](validation-0.2.1.md)

| Dimensão | Resultado | Evidência e limite |
|---|---|---|
| Estrutura e distribuição | PASS | 48 testes locais, 40 de publicação/templates/export e 8 de source. Links, YAML/JSON, identidade e reprodução determinística. |
| Documentação | PASS | 18 páginas Cortex MCP e 3 páginas oficiais Palo Alto, com escopo registrado por alegação. Formatos Gemini conferidos em fontes Google. |
| Comportamento offline selecionado | PASS | 6 cenários em contextos novos, 4 Skills, julgamento pelo autor e respostas integrais retidas. |
| Corpus e outros agentes | NOT RUN | 317 casos escritos. Outros 311 casos não executados nesta revisão. Sete Skills receberam refresh documental sem nova execução comportamental. |
| Estrutura do export Gemini | PASS | 11 ZIPs com SKILL.md na raiz, recursos iguais à fonte, layout CLI e conhecimento Gems com todos os Markdown de runtime. |
| Importação, busca de conhecimento e comportamento no Gemini | NOT RUN | Sem sessão Gemini Apps/Gems/CLI. Nenhuma execução de modelo Gemini foi medida. |
| Importação e descoberta no ChatGPT | NOT RUN | Pacotes preparados, instalação da conta não alterada. |
| Cortex editor, compilação e execução | NOT RUN | Sem tenant, parser simulado, Data Model aplicado ou evento processado. |
| Aprovação independente de release | NOT RUN | Os resultados são autorais e as respostas foram julgadas pelo autor. |

[Comandos, resultados e ambiente](static-checks-2026-11-26.json). Os testes do export exercitam fonte exata, seleção de arquivos, entrada única, hashes e reconstrução. A avaliação de respostas usou contextos isolados com somente runtime e cenário. Ela verifica decisões de diagnóstico e portabilidade e não mede eficácia operacional.

Distribuições históricas preservadas e verificadas contra seus próprios manifests. A revisão atual compara o plugin e os exports à fonte atual. O registro de UI de outubro continua limitado ao plugin 0.1.1. Publicar o repositório não instala um conector no Gemini.

Próxima validação operacional: carregar as Skills no host escolhido, verificar leitura das referências e o diagnóstico com amostras sanitizadas, e validar regras no editor/simulador Cortex do ambiente autorizado.
