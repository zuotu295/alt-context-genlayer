# Alt Context

[Stable Studionet deployment](https://explorer-studio.genlayer.com/address/0xEdC74Fb2DB3e7f101A9ca3498816BEAbdDF9ec02) · [Chain evidence](evidence/README.md) · [GenVM lint and SDK validation](evidence/genvm-lint.txt)

A release register for page-specific image alternatives. Editors freeze a slot's role and essential facts, then submit the candidate alternative together with its actual neighboring page text. A separate publisher controls which reviewed revision is active. This gives a content pipeline an auditable answer to “which alternative may ship in this exact context?”

- **Decorative:** the alternative must be empty.
- **Informative:** essential facts may be conveyed by the surrounding text or the alternative.
- **Functional:** the alternative itself must name the action or destination. Adjacent context cannot rescue an inaccessible link name.

For semantic reviews each validator independently produces the purpose decision and missing fact indices. Indices are normalized and the entire vector must match. Invalid outputs and disagreements cannot clear a revision. A blocked replacement preserves the previously published alternative. The publisher can select only the latest cleared revision.

| Method | Caller | Result |
| --- | --- | --- |
| `define(key, mode, facts_json)` | Editor | Creates a slot with immutable purpose and facts |
| `propose(key, context, alternative)` | Editor | Appends a pending revision |
| `assess(key, revision)` | Any signer | Stores the full review and clears or blocks the revision |
| `publish(key, revision)` | Named publisher | Makes a cleared revision active |
| `get_slot(key)` | Anyone | Returns the current slot and revision history as JSON |

The editor supplies the image facts and surrounding copy. The contract does not inspect source imagery, resolve DOM names, or claim compliance with an accessibility standard. Use one slot for each independently reviewed page placement.

## Reproduce

Install Node dependencies with `npm ci` and run `npm test`. The exact SDK declaration is in [the contract](contracts/alt_context.py). For lint, run `GENVM_VERSION=v0.2.16 genvm-lint check contracts/alt_context.py` using genvm-linter 0.11.0. For the live example, run `npm run live` with distinct funded test signers in `STUDIO_OWNER_KEY` and `STUDIO_DELEGATE_KEY`, or use `STUDIO_SIGNERS=ephemeral npm run live` for fresh faucet-funded accounts. The script deploys and sends real Stable Studionet (61999) transactions. See [the runnable calls](scripts/live.mjs) for arguments and expected results. Run `npm run verify:live` to verify the published evidence without signing.
