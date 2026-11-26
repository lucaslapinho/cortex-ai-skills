# Usar as onze Skills no Gemini — 0.3.0

[Baixar export Gemini](../packages/downloads/cortex-ai-skills-0.3.0-gemini-export.zip) · [Pacotes ChatGPT/Codex](../packages/0.3.0/README.md) · [Validação](validacao.md)

Extraia o ZIP de distribuição. Ele contém onze ZIPs individuais em apps/, uma pasta cli/ e instruções/conhecimento em gems/.

## Gemini Apps com Skills

Abra Customize → Skills → Create → Upload e escolha o ZIP individual desejado em apps/. Cada ZIP possui SKILL.md na raiz e as referências, templates e exemplos locais. A pasta extraída de cada agente também pode ser enviada, quando esse fluxo aparecer. Use uma pasta com o nome canônico da Skill. Repita para os onze agentes desejados. O [guia do Google](https://support.google.com/gemini/answer/17094296) descreve o upload de arquivo, pasta ou ZIP e a revisão antes de Create.

Comece pelo cortex-platform-engineer para fontes de dados, Parsing Rules/XQLp, Data Model Rules/XDM, normalização, campos ausentes, timestamps e schema drift.

## Gemini CLI

Copie o conteúdo de cli/ para o projeto, incluindo .gemini/skills e GEMINI.md, revisando conflitos com configurações existentes. Abra o CLI nesse projeto e consulte /skills para confirmar descoberta. O [guia oficial](https://geminicli.com/docs/cli/creating-skills/) documenta essas pastas e a descoberta. A inclusão das instruções não configura o Cortex MCP. Caso deseje conectá-lo, siga a configuração atual do seu cliente e as permissões do ambiente.

## Contas que ainda exibem Gems

Crie um Gem chamado Cortex AI Skills. Cole gems/INSTRUCOES.txt e anexe os seis arquivos TXT de gems/knowledge/ no campo Knowledge. Todos os Markdown de runtime dos onze agentes são consolidados nesses arquivos, identificados por cabeçalhos RESOURCE. O [guia de Gems](https://support.google.com/gemini/answer/15146780) e o [aviso de transição](https://support.google.com/gemini/answer/18560919) descrevem os fluxos conforme o tipo de conta. Se a interface exibir Skills, use apps/.

## Primeira solicitação

```text
Use cortex-platform-engineer para revisar esta fonte de dados no XSIAM.
Quero validar coleta, Parsing e Data Model com estes logs sanitizados.
Dados disponíveis: vendor/product, dataset/schema observado, regras e erro.
Entregue o diagnóstico por etapa, mapping proposto e validação necessária.
```

Formatos e integridade foram conferidos localmente. Importação, recuperação de conhecimento, descoberta natural e execução em Gemini permanecem NOT RUN. Preserve as referências de data/versão e confirme as capacidades efetivamente disponíveis na conta.
