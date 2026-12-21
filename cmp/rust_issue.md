## Problem

`Validation` can reject a token that has expired (`exp`) or is not yet valid (`nbf`), but it cannot reject a token
because it was *issued* too long ago. Services that issue long-lived tokens still often want a hard upper bound on
how old a token may be, independent of the `exp` the issuer chose, for example after a signing policy change. Today
every caller has to decode first, read `iat` from their own claims struct and compare it by hand.

## Wanted

Add an issued-at age limit to `Validation`:

1. A new public field `max_token_age: Option<u64>` on `Validation` (seconds), default `None` (no check, behaviour
   unchanged). Document it next to the other time-related fields.
2. When it is `Some(n)`, `decode` rejects a token whose age, `now - iat`, is greater than `n` seconds.
   - `leeway` applies in the same way it does for `exp` and `nbf`.
   - A token with no `iat` is rejected with `ErrorKind::MissingRequiredClaim("iat")`.
   - An `iat` that is not an unsigned integer is rejected with `ErrorKind::InvalidClaimFormat("iat")`, consistent
     with how `exp` and `nbf` are handled.
   - An `iat` in the future (beyond `leeway`) is rejected as invalid. Pick a suitable error and document the choice.
   - Too-old tokens are rejected with a new, documented `ErrorKind` variant. It must not be reported as
     `ExpiredSignature`, so callers can tell the two cases apart.
3. The check works with every decoding path that already runs `Validation` (`decode`, and the key-set and
   JWK-based variants where they share the validation code), and is skipped, like the other claim checks, when
   the caller has not asked for it.
4. Public API and docs follow the crate's existing conventions. Adding the field must not silently break users
   who construct `Validation` through `Validation::new`.

## Acceptance criteria

- `cargo fmt --check`, `cargo clippy --all-targets --features <backend> -- -D warnings` and `cargo test` pass
  for both `aws_lc_rs` and `rust_crypto`.
- Tests cover: no limit set, token younger than the limit, token exactly at the limit, token older than the
  limit, leeway interaction, missing `iat`, non-integer `iat`, future `iat`, and that `exp` still takes effect
  independently. At least one test goes through `decode` end to end with a signed token.
- Rustdoc for the new field and error variant, with a doc example that compiles.
- An entry in `CHANGELOG.md` and a short mention in the README where `Validation` options are described.
- Open one pull request that references this issue.
