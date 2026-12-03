# Maintaining the integration references

Start with the [repository contract](../../AGENTS.md) and
[documentation conventions](../AGENTS.md).

- Keep layer names and paths consistent with the actual readers in
  [source](../../src/) and the shared [resource contracts](../resource_contracts.md).
  The project treats the shared resource trees as read-only inputs.
- Trace a threshold cited by the manuscript to the
  [claim ledger](../../data/claim_ledger.yaml) and the shared rule it records.
  Use the registered Template checkout for checks that require the real
  shared rule and manifest files.
- When a reference describes missing resources, check the
  [standalone smoke check](../quickstart.md#standalone-smoke-check).
  When it describes rule evaluation or manifest failures, use the
  [focused verification](README.md#check-manifest-and-rule-handling).
- Verify all new relative links and heading fragments from the file that
  contains them.
