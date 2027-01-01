# Telegraph S2P2 submission package (ready — NOT submitted)

- Rules: https://anjoman.ai/dashboard/hackathon/season-2/part-2/rules
  17 Dec 2026 – 1 Jan 2027 23:59 UTC (= 2 Jan 2027 06:59 WIB), $3,000 total.
  Pool Material track: 3 × $200 per rules page (GitHub bounties README says
  2 × $300 — discrepancy noted; rules page treated as authoritative).
- Identity: kangpenyet3@gmail.com / GitHub kangpenyet3 / Sepolia burn wallet.

## Contribution inventory (paste)
Track: Evaluation Pool Material. Mission: Consumer Platform / Personal Agent.
Intent: LANGUAGE_TRANSLATION_GENERAL. 40 original Indonesian↔English
preference pairs (prompt/truth/chosen/rejected) targeting idiom, negation,
number/time preservation, register and false friends. Validator enforces the
published node limits + near-duplicate check (0 errors, 40 rows). A token-F1
baseline scores only 10/40 — word-for-word rejected answers are lexically
closer to the reference than natural chosen ones — showing why judgment
scoring is needed. No copied corpus.

## Free-route verification (no real money)
- Eval-pool upload: "There is no fee or bond for uploading" (official docs);
  signed with an Ethereum key, chain_id 11155111 (Ethereum Sepolia testnet).
- Telegraph MCP meaningful use: wallet mode = Sepolia test USDC from
  anjoman.ai/dashboard/faucet (1 claim/24h) + a little Sepolia ETH from a public
  faucet, moved into escrow (`fund 1` ≈ 100 asks at ~$0.01). Testnet only.
  API-key mode instead spends an Anjoman balance — avoid unless balance is
  testnet-funded; do NOT deposit real funds.
- Miner track would need a refundable test-USDC bond ($1 first intent) +
  public hosting — deliberately NOT chosen, to stay deposit-free.

## Still needed before submitting (blockers, in order)
1. Register via official entry flow (anjoman.ai) as kangpenyet3@gmail.com;
   choose mission/track. Optionally `/claim` on the mission GitHub issue.
2. Upload rows: `CONTRIBUTOR_PRIVATE_KEY=<Sepolia burn key> python3 upload.py --execute`
   then check row states via GET /api/evalpool/status?intent_id=LANGUAGE_TRANSLATION_GENERAL
   (quarantine → admitted/rejected counts = evidence).
3. MCP evidence: install Telegraph MCP, fund Sepolia escrow from faucet only
   (spend limit set), run one mission-related translation ask, save request +
   result + client/version + network (Ethereum Sepolia) + cost.
4. Push this folder to public GitHub (kangpenyet3); record 2–5 min demo.
5. Final entry at https://anjoman.ai/dashboard/submit before deadline.
   Prize payout may involve identity/tax checks per official terms — only if won.
