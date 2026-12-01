import hashlib, os, json

S = 16                       # scoops per nonce (real Burst uses 4096)
MINERS = {"Misbah": 400, "Vaishnavi": 300, "Vedamurthy": 200, "Vijay": 100}  # nonces = disk capacity
BLOCKS = 20

def H(*p):
    return hashlib.sha256("|".join(map(str, p)).encode()).digest()

def make_plot(acct, n):
    path = f"plots/{acct}.plot"
    if os.path.exists(path):
        return path
    with open(path, "wb") as f:
        for nonce in range(n):
            for s in range(S):
                f.write(H(acct, nonce, s))      # 32 bytes per scoop
    return path

def scoop_of(gensig, height):
    return int.from_bytes(H(gensig, height), "big") % S

def best_deadline(acct, n, gensig, height, base_target):
    sc, best = scoop_of(gensig, height), None
    with open(f"plots/{acct}.plot", "rb") as f:
        for nonce in range(n):
            f.seek((nonce * S + sc) * 32)       # read ONE scoop per nonce
            v = int.from_bytes(H(f.read(32), gensig)[:8], "big")
            d = v // base_target
            if best is None or d < best[0]:
                best = (d, nonce)
    return best

def verify(acct, nonce, gensig, height, base_target, claimed):
    """Validator recomputes ONE scoop - cheap, no plot file needed."""
    data = H(acct, nonce, scoop_of(gensig, height))
    return int.from_bytes(H(data, gensig)[:8], "big") // base_target == claimed

def block_hash(b):
    return hashlib.sha256(json.dumps(b, sort_keys=True).encode()).hexdigest()

if __name__ == "__main__":
    os.makedirs("plots", exist_ok=True)
    print("== Step 1: Plot generation ==")
    for m, n in MINERS.items():
        make_plot(m, n)
        print(f"  {m}: {n} nonces plotted")

    total = sum(MINERS.values())
    base_target = 2**64 // (total * 10)         # tunes ~10s average deadline
    gensig, prev = H("genesis"), "0" * 64
    wins, chain, clock = {m: 0 for m in MINERS}, [], 0

    print("\n== Steps 2-8: Mining blocks ==")
    for h in range(1, BLOCKS + 1):
        results = {m: best_deadline(m, n, gensig, h, base_target) for m, n in MINERS.items()}
        winner = min(results, key=lambda m: results[m][0])
        d, nonce = results[winner]
        assert verify(winner, nonce, gensig, h, base_target, d), "invalid proof!"
        clock += d
        txs = [f"tx{h}-1", f"tx{h}-2"]          # dummy transactions
        blk = {"height": h, "prev": prev, "miner": winner, "nonce": nonce,
               "deadline_s": d, "time": clock, "txs": txs}
        prev = block_hash(blk)
        chain.append(blk)
        wins[winner] += 1
        gensig = H(gensig, winner)              # new challenge from chain state
        print(f"Block {h:>3} | winner={winner:<10} | deadline={d:>3}s | hash={prev[:12]}")

    print("\n== Blocks won vs disk capacity ==")
    for m, n in MINERS.items():
        print(f"  {m:<10} capacity {n/total:5.0%}  ->  blocks won {wins[m]/BLOCKS:5.0%}")
    json.dump(chain, open("chain.json", "w"), indent=2)
    print("\nChain saved to chain.json")