"""Check the hash chain of ledger.jsonl (no dependency)."""
import hashlib, json
prev, n = "0" * 64, 0
for line in open("ledger.jsonl", encoding="utf-8"):
    e = json.loads(line)
    body = {k: v for k, v in e.items() if k not in ("prev", "hash")}
    canon = json.dumps(body, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    assert e["prev"] == prev and hashlib.sha256((prev + canon).encode()).hexdigest() == e["hash"], f"line {n + 1}"
    prev, n = e["hash"], n + 1
print(f"OK: {n} events, chain intact, last hash {prev}")
