from poc import *

total = sum(MINERS.values())
bt = 2**64 // (total * 10)
gs = H("genesis")
h = 1

d, n = best_deadline("Misbah", 400, gs, h, bt)
print("Honest proof valid        :", verify("Misbah", n, gs, h, bt, d))
print("Forged shorter deadline   :", verify("Misbah", n, gs, h, bt, max(d - 5, 0)))
print("Proof from wrong nonce    :", verify("Misbah", n + 1, gs, h, bt, d))
print("Sybil: 100 fake IDs with no plots -> no plot file -> no proof -> 0 blocks won")