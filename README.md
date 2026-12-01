# Proof of Capacity (PoC) Consensus Prototype

> A Python simulation of Proof of Capacity (Proof of Space) blockchain consensus, where block-production rights are decided by committed disk storage instead of a hashing race.

**ABL-2 project** | Blockchain Traced AI (S7CCSPE05) | VII Sem CSE (AI&ML)
Siddaganga Institute of Technology, Tumakuru | Guide: Dr. Mahesh Kumar M

**Team:** Misbah D (1SI23CI025), Vaishnavi A Hachadad (1SI23CI056), Vedamurthy M S (1SI23CI059), Vijay S L (1SI23CI061)

## Overview
Proof of Capacity (used by Burst and Signum) lets miners pre-generate plot files on disk. For each block, a challenge is derived from the chain state, every miner reads one value per nonce from their plot, and the miner with the shortest deadline forges the block. Validators check the claim by recomputing a single value.

This project implements that cycle end to end and demonstrates it with live runs and attack tests. It builds on our ABL-1 technical analysis of PoC.

## Features
- Plot file generation on disk (disk capacity modelled as number of nonces)
- Challenge generation from a generation signature and block height
- Deadline-based winner selection
- Proof verification by recomputing a single scoop
- Hash-linked blocks saved to `chain.json`
- Attack demos: forged deadline, wrong nonce, Sybil identities, 51% majority capacity

## Tech stack
Python 3.10+ (standard library only: hashlib, json, os). No external packages.