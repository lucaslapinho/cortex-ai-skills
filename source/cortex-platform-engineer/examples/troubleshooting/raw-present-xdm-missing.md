# Raw event present, XDM field missing

Synthetic Cortex XSIAM scenario. The analyst reports one raw event in a known dataset, a missing normalized target address, and an apparently healthy integration. Dataset name, exact schema and tenant version remain unspecified.

The strongest starting observation is the supplied raw event. Check its timestamp and identity match the failed modeled query. Competing explanations include a missing/invalid model, wrong source-to-target mapping, absent source value, restricted data visibility, query filter/time mismatch and an accelerated copy reflecting an older rule revision.

| Check | Discriminating evidence |
|---|---|
| Actual raw schema and sample | Does a destination address exist, and is it scalar or an array? |
| Current model for that dataset | Is the destination leaf mapped with correct direction and datatype? |
| Model diagnostics and parsing/model error records | Was the rule disabled or compilation rejected? |
| Same event in regular mode | Does the revised mapping work on the old raw event? |
| Accelerated query configuration and coverage | Was a pre-change model materialized at ingestion, or did the query fall back? |
| Consumer identity, timeframe and filters | Does the same row remain visible without the restrictive condition? |

Do not resolve the issue by assigning to `XDM_ALIAS.ip`. Inspect a concrete current XDM leaf for the target direction. An alias is useful for a broader filter but does not substitute for a field mapping.

Next evidence request is the sanitized raw event, observed dataset/schema, current model section and exact query/error. Provide a rule only after these determine its contract. In a read-only diagnosis, configuration rollback is N/A because no change occurs. A proposed model change retains the old rule and validates a bounded marker before and after restore. Document review supports the procedure in the dated source register. S/C/E NOT RUN for this illustrative scenario.
