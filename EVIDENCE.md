# Evidence — Telegraph Season II Part 2 (1 Jan 2027)

Entrant: kangpenyet3 (kangpenyet3@gmail.com), registered on anjoman.ai for
Season II · Part 2 (badge "Registered" on /dashboard/submit). Anti-duplicate
checked first: no prior submissions, no prior eval material, no prior repo.

Track: Evaluation Pool Material · Mission: Consumer Platform / Personal Agent
· Intent: `LANGUAGE_TRANSLATION_GENERAL`

## Eval-pool upload (devnode, Ethereum Sepolia chain 11155111)

- File: `data/language_translation_id_en.jsonl`, 40 rows, 18,616 bytes,
  sha256 `362685fe7a271154f263c14105e0513bdf01502d804abb801fa335eb9d974f97`
- Validator: 0 errors, token-F1 baseline discrimination 10/40. Tests: 2/2 pass.
- Signed upload (EIP-191, no fee/bond for uploading per official docs) from
  submitter `0x5314DF81e1A01c5A22CF8E22dfa46F62FF7768Fa`:
  HTTP 200, received 40, accepted 40, duplicate 0, rejected 0,
  material_check checked 20 / complete 20 / needs_review 0 / rejected 0 /
  pending 20 at upload time.
- Row states via `GET /api/evalpool/submissions/mine` afterwards:
  31 admitted, 9 quarantine (`material_check_pending`), 0 rejected
  (checked 1 Jan 2027 ~22:23 WIB; pending rows continue to be checked).

## Telegraph MCP meaningful use (testnet only)

- Client: `@telegraphprotocol/telegraph-protocol-mcp` v2.4.5 (stdio, wallet
  mode), node `https://devnode.telegraphprotocol.com`, network eip155:11155111.
- Spend limits set: max $0.05/ask, $0.10/day, ask budget $0.01.
- Funding: Sepolia test USDC only (`0xcc194e1a843B658526D0D5C431f670028582Ae17`,
  no real value). Faucet claim of 5 test USDC landed in the Anjoman smart
  wallet `0xE420b73E508cF9d7634bF98B4D74d6e4eF5db5dC`; the MCP wallet was funded
  with 1 minted test USDC (official docs: anyone can mint the test token),
  0.1 deposited to escrow `0x72a70e949362670Bf8bceAd24eFC5b8f950aa08b`
  (deposit tx `0xe79aa5e1058f9e319298442635f76ee9d615e0ce26e0e4336ded5575bf0d3c64`).
- Request (`telegraph_ask`, intent `LANGUAGE_TRANSLATION_GENERAL`):
  text "Jangan lupa membawa payung, langitnya sudah mendung sejak pagi.",
  target_language "English".
- Result: "Don't forget to bring an umbrella, the sky has been cloudy since
  morning." Miner: LiveCert (id 7187). Cost: $0.01 test USDC, escrow rail,
  epoch 327, receipt_hash
  `0x175fe4bbc657a694396f9671a210df3f766b63fbad1f60737f2d668c8a22b7f2`,
  signal_hash
  `0x60409faf6c4acccd3b19bb2781fdcd69572dba974e01552d7d7f376161aa7b44`,
  answered 2027-01-01T15:22:17Z.

## Known blocker for the website final entry

The /dashboard/submit flow only opens the final entry after material is
registered on-chain via `scripts/contribute_eval_material.py`, which posts a
refundable bond of 1 USDC per Intent. The entrant's standing free-only rule
(no bond/deposit upfront) stops at that step, so the website final entry was
not submitted from this package; the eval-pool rows themselves are live on
the devnode as shown above. No real funds were spent anywhere.
