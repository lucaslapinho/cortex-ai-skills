# Scoped official-source review — 2026-11-26

Eighteen pages were retrieved with Cortex Documentation MCP getPage after targeted search. Three additional Palo Alto product pages were opened through web retrieval. Source summaries and their product boundaries are in each Skill's dated refresh. This review revisits selected claims, with a deeper data-source/parsing/modeling workflow. Earlier sources keep their dates.

| ID | URL | Retrieval |
|---|---|---|
| PR1 | [PR1](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/configure-cortex-xsiam/data-management/parsing-rules) | Cortex MCP getPage |
| PR2 | [PR2](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/configure-cortex-xsiam/data-management/parsing-rules/create-parsing-rules) | Cortex MCP getPage |
| PR3 | [PR3](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/configure-cortex-xsiam/data-management/parsing-rules/parsing-rules-file-structure-and-syntax) | Cortex MCP getPage |
| DM1 | [DM1](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/configure-cortex-xsiam/data-management/data-model-rules) | Cortex MCP getPage |
| DM2 | [DM2](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/configure-cortex-xsiam/data-management/data-model-rules/troubleshooting-data-model-rules) | Cortex MCP getPage |
| DM3 | [DM3](https://cortex-docs.paloaltonetworks.com/xsiam-data-model-schema) | Cortex MCP getPage |
| DM4 | [DM4](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/configure-cortex-xsiam/data-management/data-model-rules/accelerated-cortex-data-modeling) | Cortex MCP getPage |
| DM5 | [DM5](https://cortex-docs.paloaltonetworks.com/cortex-xsiam-developer-guide/cortex-xsiam-development-guide/data-modeling-rules/create-data-model-rules) | Cortex MCP getPage |
| DS1 | [DS1](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/reference-and-developer-docs/role-based-access-control/configuration-permissions/data-sources-permissions) | Cortex MCP getPage |
| AL1 | [AL1](https://cortex-docs.paloaltonetworks.com/xsiam-data-model-schema/aliases) | Cortex MCP getPage |
| AL2 | [AL2](https://cortex-docs.paloaltonetworks.com/xsiam-data-model-schema/aliases/ip) | Cortex MCP getPage |
| ER1 | [ER1](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/configure-cortex-xsiam/data-management/parsing-rules/troubleshooting-parsing-rules-errors) | Cortex MCP getPage |
| XQ1 | [XQ1](https://cortex-docs.paloaltonetworks.com/xql-command-reference-guide/readme/functions/regextract) | Cortex MCP getPage |
| DE1 | [DE1](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/detect-investigate-and-respond-to-threats/threat-management/detection-rules/what-are-detection-rules/whats-a-correlation-rule/create-a-correlation-rule) | Cortex MCP getPage |
| PB1 | [PB1](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/configure-cortex-xsiam/automations/playbooks/build-your-playbook/add-objects-from-the-task-library/add-ai-prompt-tasks) | Cortex MCP getPage |
| TH1 | [TH1](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/reference-and-developer-docs/graph-search/what-is-graph-search) | Cortex MCP getPage |
| TI1 | [TI1](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/detect-investigate-and-respond-to-threats/threat-management/threat-intel-management/get-started-with-threat-intel-management/indicator-lifecycle) | Cortex MCP getPage |
| CL1 | [CL1](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/cortex-cloud-ai-security/what-is-cortex-cloud-ai-security) | Cortex MCP getPage |
| FW1 | [FW1](https://docs.paloaltonetworks.com/ngfw/help/12-2/panorama-web-interface/panorama-commit-operations) | Official vendor web page |
| SA1 | [SA1](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-overview) | Official vendor web page |
| AI1 | [AI1](https://docs.paloaltonetworks.com/prisma-airs/getting-started/prisma-airs-platform-architecture) | Official vendor web page |

## Material decisions

- Retain the platform agent as the owner of source-to-query readiness, adding specific parser/model resources. Preserve all eleven identities.
- Require actual dataset/schema and routing evidence for complete executable rules. Source availability and query visibility need their own observations.
- XQLp has dedicated sections and restrictions. Preserve the documented wording ambiguity about permitted functions rather than extrapolating a universal allowlist.
- Regular/on-read and accelerated/on-write have different time semantics. Evaluate old raw events under regular mode when testing a new model.
- Use the documented Gemini Apps Skill upload structure and CLI directories. Include Gems text knowledge for account-specific older surfaces.

## Google format sources

Consulted 26/11/2026.

- [Gemini Apps Skill upload](https://support.google.com/gemini/answer/17094296)
- [Gems transition](https://support.google.com/gemini/answer/18560919)
- [Gems knowledge files](https://support.google.com/gemini/answer/15146780)
- [Gemini CLI Skills](https://geminicli.com/docs/cli/creating-skills/)

Document retrieval confirms the stated guidance, not this account's feature availability, successful loading or product behavior. No Cortex production data or credentials were requested or exported.
