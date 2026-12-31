# Verification — template_pools_rules_tools

Run these checks from a clean checkout:

```bash
python -m pytest -q
```

| Surface | Verified by |
| --- | --- |
| Tests | `python -m pytest -q` |
| Manuscript sources | files listed in `docs/manuscript/config.yaml` exist, are non-empty, and contain no unresolved placeholders |
| Documentation | `docs/` pages and local links resolve |
| Versioning | package and manuscript match the intended version, and [citation metadata](publishing.md#preparing-a-new-edition) matches the published edition |
| Wheel | only `template_pools_rules_tools/` and distribution metadata at the root, with public resources inside the package (see [installed verification](../STANDALONE.md#verification)) |

## Inspect the installed wheel

Build a fresh wheel with the [standalone instructions](../STANDALONE.md#export-and-build)
and install it with its dependencies in a clean environment. From outside the
checkout, use that environment's interpreter to check the installed file list.

```bash
python -I - <<'PY'
from importlib.metadata import distribution

package = "template_pools_rules_tools"
files = {p.as_posix() for p in distribution(package).files or ()}
flat = {p for p in files if "/" not in p and p.endswith(".py")}
assert not flat, flat
for module in ("__init__.py", "figures/figures.py", "rules/rules_applier.py", "tools/integration.py"):
    assert f"{package}/{module}" in files, module
for kind in ("fonds", "rules", "tools"):
    prefix = f"{package}/_template_resources/{kind}/templates/"
    assert any(p.startswith(prefix) for p in files), kind
PY
```

## Expected results

Tests pass and the repository satisfies the required checks of
`docs/repository-standard.md`. Record exact command output when changing
results, figures, or manuscript claims.
