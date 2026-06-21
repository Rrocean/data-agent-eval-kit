# Data Agent production readiness checklist

## Metric and semantic layer

- [ ] Core metrics have official definitions.
- [ ] Metrics have owner and version.
- [ ] Time attribution is explicit.
- [ ] Metric grain is documented.
- [ ] Deprecated tables are marked.

## SQL generation

- [ ] SQL target engine is explicit.
- [ ] Warehouse large tables require partition filters.
- [ ] Sensitive fields are blocked.
- [ ] Dangerous DDL/DML is blocked.
- [ ] Join amplification is checked.

## Evaluation

- [ ] P0 cases are defined.
- [ ] Gold Cases include baseline SQL.
- [ ] Bad Case taxonomy is used.
- [ ] Regression runs before prompt/model changes.
- [ ] P0 pass rate is 100% before production release.

## Observability

- [ ] User question is logged.
- [ ] Retrieved schema is logged.
- [ ] Generated SQL is logged.
- [ ] SQL review result is logged.
- [ ] Execution latency is logged.
- [ ] Failure node is logged.

## Governance

- [ ] Permission system is respected.
- [ ] Sensitive outputs are masked or denied.
- [ ] Audit logs are retained.
- [ ] Human confirmation exists for high-risk actions.

