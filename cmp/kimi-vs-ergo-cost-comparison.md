# Orchestrator cost comparison: Kimi K3.1 vs Amazon Ergo 1.0

We ran the Attoforce factory agent on the same kind of task with only the orchestrator model changed. All model
roles (main agent, sub-agent tiers, critic) used one model per run. One run per model per task, issue given to the
agent with an identical prompt.

| Task | Repo | Kimi PR | Ergo PR |
|---|---|---|---|
| Python: add `refresh` (sliding expiration) to `TimestampSigner` and `TimedSerializer` | itsdangerous | #14 | #15 |
| Rust: add `Validation::max_token_age` (`iat`-based age limit) | jsonwebtoken 12.0.0 | #4 | #3 |

## Cost

| | Kimi K3.1 | Ergo 1.0 | Ratio |
|---|---|---|---|
| Python | $9.13 | $0.47 | 19.3x |
| Rust | $4.19 | $0.49 | 8.5x |
| **Total** | **$13.32** | **$0.97** | **13.7x** |

Cost is metered tokens (CloudWatch, all agents included) times AWS list price, not the AWS bill. Prices per 1M
tokens (input / output / cache read / cache write): Kimi K3.1 via the India profile 4.40 / 22.00 / 0.22 / 5.50,
Ergo 1.0 via the global profile 1.00 / 3.00 / 0.03 / 1.25.

## Details

| | Python: Kimi | Python: Ergo | Rust: Kimi | Rust: Ergo |
|---|---|---|---|---|
| Wall time | 11.5 min | 10.0 min | 9.0 min | 11.3 min |
| Output tokens | 150,783 | 57,643 | 67,733 | 46,187 |
| Cache read tokens | 13.75M | 3.26M | 4.69M | 5.44M |
| Cache write tokens | 506k | 163k | 303k | 152k |
| Bedrock calls | 208 | 58 | 94 | 88 |
| Main-agent tool calls | 165 | 67 | 92 | 88 |
| Review sub-agents | 4 | 0 | 2 | 0 |
| **Cost** | **$9.13** | **$0.47** | **$4.19** | **$0.49** |

## Quality

Both models produced working PRs with CI green on both tasks.

- **Python:** Kimi's PR was slightly more polished (kept raw payload bytes, typed overloads, review sub-agents).
  Ergo's was correct but re-serialized the payload and had a looser return type.
- **Rust:** near-identical core logic. Ergo added a JWK end-to-end test; Kimi had longer docs. Both suites caught
  all 7 injected bugs.

## Caveats

- One run per model per task, so the cost gap is clear but the quality gap is a thin sample.
- Billed cost is not yet confirmed. Check Cost Explorer on or after 2026-12-06.
- Part of the gap is profile pricing: Kimi ran through the India profile, Ergo through the global one.
- Excludes infrastructure cost (sandbox, NAT) and one blocked Ergo attempt (about $1.73), which failed on a setup
  issue and was rerun.
