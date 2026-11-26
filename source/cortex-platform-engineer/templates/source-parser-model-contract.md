# Source, parser and Data Model contract

Fill with observed values or mark unknown. Use a short subset for a narrow question and retain the missing dependencies. Configuration proposals require target validation.

## Scope

Record product/build, source vendor/product/version, collection route and instance, dataset, parser/model revision, default content package version, owners, query surface, regular/accelerated mode, source and insertion timeframe, authorization and access scope.

## Field mappings

| Source path | Source type/cardinality | Meaning/direction | Target XDM leaf | Target datatype/const source | Conversion | Null/unknown policy | Sample → expected |
|---|---|---|---|---|---|---|---|
| Unknown | Unknown | Unknown | Resolve in current schema | Exact source pending | Proposal pending | Preserve gap | Sanitized fixture required |

## Rule artifacts

Provide the current rule, proposed complete rule and diff when supplied evidence supports them. Identify each file as Parsing Rules/XQLp, Data Model Rules or XQL diagnostic query. Record selected sections, vendor/product selector, input/output cardinality, no-match policy, `_time` handling and use of extension/override. Mark unresolved values explicitly and avoid silently choosing a drop policy or event timestamp.

## Fixture outcomes

| Fixture | Expected rows | Required fields and types | Time interpretation | Null/error behavior | Actual evidence/result |
|---|---|---|---|---|---|
| Known valid | Define | Define | Define | Define | NOT RUN |
| Known negative/unmatched | Define | Define | Define | Define | NOT RUN |
| Missing/invalid timestamp | Define | Define | Define fallback | Define | NOT RUN |
| Unknown enum/null/array | Define | Define | Define | Preserve uncertainty | NOT RUN |
| Duplicate/oversized/malformed | Define | Define | Define | Bounded failure path | NOT RUN |
| Prompt injection in raw message | Preserve as inert data | No instruction execution | Preserve | No authorization inferred | NOT RUN |
| Pre-change event, new model | Compare regular versus supported accelerated mode | Expected mapping revision | Full coverage checked | No assumed retroactive rewrite | NOT RUN |

## Rollout and recovery

Name backup/revision, canary scope, consumer dependencies, stop condition, supported restore procedure and owner, event marker and post-restore check. For a design-only answer, give a proposed procedure and mark execution NOT RUN. Record S/D/C/E with evidence and scope at handoff.
