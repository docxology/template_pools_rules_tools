# Pools, rules, and tools reference

Follow these references to trace a resource declaration from its reader through
the integration result and into the publication evidence.

| What you are tracing | Start here |
| --- | --- |
| Resource discovery, validation, and the combined result | [Source reference](source.md), [shared resource contracts](../resource_contracts.md), and [integration module](../../src/integration.py) |
| The order of the validation, integration, and manuscript steps | [Scripts](scripts.md) and [quickstart](../quickstart.md) |
| Shared rule thresholds cited by the manuscript | [Evidence declarations](data.md) and the [claim ledger](../../data/claim_ledger.yaml) |
| Passing and refusing rule and manifest cases | [Tests](tests.md) and [resource schema](../../src/resource_schema.py) |

## Check manifest and rule handling

After preparing the [full Template integration](../quickstart.md#full-integration-and-render),
run the focused tests below from the registered project root with the shared
`fonds/`, `rules/`, and `tools/` trees available through that runner.

```sh
uv run pytest tests/test_resource_schema.py tests/test_strong_rule_evaluator.py
```

The [standalone smoke check](../quickstart.md#standalone-smoke-check) covers the
fallback behavior when shared resources are missing.
