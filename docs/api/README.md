# API and CLI interface index

This directory is the Template docs-layout API index for
`template_pools_rules_tools`, the standalone exemplar integrating passive
fonds resources, governance rule sets, and executable tools.

- [index.md](index.md) — module and entry-point index.
- [Reference set](../reference/) — detailed source/data/scripts/tests references.
- [Resource contracts](../resource_contracts.md) — fonds/rules/tools resource
  conventions and packaged `_template_resources/` layout.
- [Implementation history](../implementation_history.md) — module and orchestration evolution.

## Package modules (`src/template_pools_rules_tools/`)

| Module | Public surface |
| --- | --- |
| `tools/fonds_reader.py` | Read and validate packaged fonds templates/data |
| `tools/tools_invoker.py` | Invoke declared tool entries and return typed results |
| `tools/integration.py` | Integrate fonds, rules, and tools into manuscript/report outputs |
| `tools/type_defs.py` | Typed result/contract shapes |
| `rules/rules_applier.py` | Apply soft/strong rule sets |
| `rules/strong_rule_evaluator.py` | Evaluate formal strong-rule constraints fail-closed |
| `figures/` | Deterministic figure support, cover/rule-hierarchy figures, manuscript variables |

## Script entry points (`scripts/`)

- `01_validate_sources.py` — validate resource inputs before integration.
- `02_run_integration.py` — run resource/rule/tool integration.
- `03_generate_manuscript.py` — generate manuscript variables/inputs.
- `04_validate_strong_rules.py` — evaluate strong rules fail-closed.
- `05_generate_figures.py` — generate figures and provenance registry.
- `z_generate_manuscript_variables.py` — Template-required token-generation entry point.

## Verification

```bash
uv sync --locked --extra dev
uv run --no-sync pytest tests/ --cov=src --cov-fail-under=90
```

See [README.md](../../README.md) and [STANDALONE.md](../../STANDALONE.md) for
the full quickstart; packaged resources are under `_template_resources/`.
