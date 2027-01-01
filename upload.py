"""Upload eval-pool rows to the Telegraph testnet node — DRY RUN by default.

No fee or bond for uploading (published docs). The upload is an EIP-191
personal_sign signature over the exact body hash, chain_id 11155111
(Ethereum Sepolia). This script never sends anything unless --execute is
passed AND CONTRIBUTOR_PRIVATE_KEY is set in the environment (a burn/testnet
key only). It was NOT executed for this entry package.
"""
import argparse, hashlib, json, os, secrets, sys
from pathlib import Path
from validate import validate

NODE = "https://devnode.telegraphprotocol.com"
INTENT = "LANGUAGE_TRANSLATION_GENERAL"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default="data/language_translation_id_en.jsonl")
    ap.add_argument("--execute", action="store_true", help="actually POST (requires CONTRIBUTOR_PRIVATE_KEY)")
    args = ap.parse_args()
    rows, errors, wins = validate(args.file)
    body = Path(args.file).read_bytes()
    print(f"rows={len(rows)} errors={errors} discrimination={wins}/{len(rows)}")
    print(f"body_sha256={hashlib.sha256(body).hexdigest()} bytes={len(body)}")
    print(f"POST {NODE}/api/evalpool/submissions?intent_id={INTENT}&submitter=<address>")
    if errors: sys.exit(1)
    if not args.execute:
        print("DRY RUN: nothing signed, nothing sent. Re-run with --execute + CONTRIBUTOR_PRIVATE_KEY (Sepolia burn key) to upload.")
        return
    key = os.environ.get("CONTRIBUTOR_PRIVATE_KEY")
    if not key: sys.exit("CONTRIBUTOR_PRIVATE_KEY not set; refusing")
    # Signing + POST intentionally delegated to Foundry `cast` per official docs,
    # so no private key is handled by this script's own crypto code.
    import subprocess, urllib.request
    addr = subprocess.check_output(["cast", "wallet", "address", "--private-key", key], text=True).strip()
    nonce = secrets.token_hex(16)
    msg = (f"Telegraph eval-pool submission v1\nintent_id: {INTENT}\n"
           f"body_sha256: {hashlib.sha256(body).hexdigest()}\nnonce: {nonce}\nchain_id: 11155111")
    sig = subprocess.check_output(["cast", "wallet", "sign", "--private-key", key, msg], text=True).strip()
    req = urllib.request.Request(
        f"{NODE}/api/evalpool/submissions?intent_id={INTENT}&submitter={addr}",
        data=body, method="POST",
        headers={"Content-Type": "application/x-ndjson",
                 "X-Evalpool-Signature": sig, "X-Evalpool-Nonce": nonce})
    with urllib.request.urlopen(req, timeout=60) as r:
        print(r.read().decode())

if __name__ == "__main__":
    main()
