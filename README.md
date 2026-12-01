# Alt Context

[Stable Studionet deployment](https://explorer-studio.genlayer.com/address/0xEdC74Fb2DB3e7f101A9ca3498816BEAbdDF9ec02) · [Chain evidence](evidence/README.md) · [GenVM lint and SDK validation](evidence/genvm-lint.txt)

Alt Context is a release register for page-specific image alternatives. Editors define a placement's purpose and essential facts, then submit a candidate alternative with the neighboring page text. A separate publisher controls which reviewed revision becomes active. The result is an auditable answer to which alternative may ship in a specific page context.

## Review semantics

- **Decorative:** the alternative must be empty.
- **Informative:** each essential fact may be conveyed by equivalent surrounding text or by the alternative.
- **Functional:** the alternative itself must identify the action or destination. Adjacent text cannot compensate for an inaccessible link name.

For semantic reviews, validators independently produce a purpose decision and the indices of facts they consider missing. The contract normalizes the result and requires the full decision vector to agree. Invalid output or disagreement cannot clear a revision. The review prompt treats editor-supplied JSON as untrusted data; the contract does not grant page content authority over the review instructions.

## State lifecycle

A revision moves from **PROPOSED** to either **CLEARED** or **BLOCKED**. Only the named publisher can move the latest cleared revision to **PUBLISHED**. A blocked replacement does not change the active revision. A new proposal can be added only after the previous revision is blocked or published, and each slot is limited to eight revisions.

| Method | Caller | Result |
| --- | --- | --- |
| **define(key, mode, facts_json)** | Editor | Creates a slot with immutable purpose and facts |
| **propose(key, context, alternative)** | Editor | Appends a pending revision |
| **assess(key, revision)** | Any signer | Stores the agreed review and clears or blocks the revision |
| **publish(key, revision)** | Named publisher | Makes a cleared revision active |
| **get_slot(key)** | Anyone | Returns the slot and revision history as JSON |

## Scope and limitations

The editor supplies the image facts and surrounding copy. The contract does not inspect source imagery, resolve DOM names, verify the rendered page, or certify conformance with an accessibility standard. The semantic result is a consensus-backed review of supplied text, not a substitute for testing the actual page with assistive technology. Use one slot for each independently reviewed page placement.

## Reproduce

Install Node dependencies with **npm ci** and run **npm test**. The exact GenLayer SDK declaration is in the contract source. For lint, run **GENVM_VERSION=v0.2.16 genvm-lint check contracts/alt_context.py** using genvm-linter 0.11.0.

The live example uses distinct funded editor and publisher signers through **STUDIO_OWNER_KEY** and **STUDIO_DELEGATE_KEY**, or fresh faucet-funded accounts with **STUDIO_SIGNERS=ephemeral**. **npm run live** deploys a new instance and sends live Stable Studionet (61999) transactions. It is not a read-only check of the published deployment. Run **npm run verify:live** to verify the published evidence without signing or submitting transactions.
