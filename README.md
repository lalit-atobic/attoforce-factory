# attoforce-factory

Working files from a sandbox deployment of the Attoforce factory, an AWS-hosted coding agent that starts a run when it is @mentioned on a GitHub issue or pull request. The repository records how the deployment was tested and how two orchestrator models compared on the same tasks.

## Contents

| Path | What it holds |
|---|---|
| `cmp/` | Model comparison: Kimi K3.1 against Amazon Ergo 1.0. Includes the cost write-up (`kimi-vs-ergo-cost-comparison.md`), the task issue text (`rust_issue.md`), the resulting PR diffs and metadata (`pr14`, `pr15`, `rpr3`, `rpr4`), run snapshots and tool-use data, and `teardown.sh`, which deletes the CloudFormation stacks in dependency order. |
| `probe/` | `run_local.py` runs one task against a chosen model locally and counts tool calls. |
| `cli-dist/` | Built wheel of the `attoforce_factory_client` CLI (v0.1.1). |
| `tools/` | `package.json` and lockfile for the Node tooling used in the tests. |

## Comparison summary

The same kind of task was given to each model, with one run per model per task. Cost is metered tokens times AWS list price, not the AWS bill.

| Task | Kimi K3.1 | Ergo 1.0 |
|---|---|---|
| Python: sliding expiration for `TimestampSigner` (itsdangerous) | $9.13 | $0.47 |
| Rust: `Validation::max_token_age` (jsonwebtoken) | $4.19 | $0.49 |
| **Total** | **$13.32** | **$0.97** |

See `cmp/kimi-vs-ergo-cost-comparison.md` for method and caveats.

## Not included

Credentials, deployment identifiers (account, ARNs, endpoints), logs, raw AWS exports, session transcripts, toolchains and virtualenvs are excluded through `.gitignore`. Several scripts here (for example `cmp/teardown.sh`) assume an AWS profile and region that only exist on the original machine, so they will not run unchanged.
