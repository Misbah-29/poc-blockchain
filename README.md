# Proof of Capacity (PoC) Consensus Prototype

ABL-2 project: Blockchain Traced AI (S7CCSPE05), SIT Tumakuru.
Team: Misbah D, Vaishnavi A Hachadad, Vedamurthy M S, Vijay S L

## What it does
A Python simulation of Proof of Capacity consensus: miners store plot files on disk,
a challenge is generated from chain state, the miner with the shortest deadline forges
the next block, and validators verify the proof by recomputing a single scoop.

## How to run
```
python poc.py          # plots, mines 20 blocks, shows capacity vs blocks won
python attack_demo.py  # forged proofs and Sybil attempts are rejected
```
Requires Python 3.10+. No extra libraries needed.

## Mapping to PoC steps
| PoC step | Function |
|---|---|
| Plot generation | `make_plot()` |
| Challenge generation | `scoop_of()` + generation signature |
| Proof calculation | `best_deadline()` |
| Block producer selection | `min()` over deadlines in main loop |
| Block verification | `verify()` |
| Block acceptance | hash-linked blocks saved to `chain.json` |

## Results
![run](docs/run100.png)
![attack](docs/attack.png)

## Limitations
Single-machine simulation (no real P2P networking), reduced scoop count, no slashing,
no transaction signatures.