# Bwokchain - Python Blockchain from Scratch

An educational, dependency-free blockchain written completely from scratch in Python. Designed to understand blockchain internals, cryptographic tamper-evidence, chain coordination, and consensus rules from first principles.

---

## 🚀 Current Features

### 1. `Block` Structure (`block.py`)
- **Metadata Fields:**
  - `index`: Block height in the chain (0-indexed).
  - `timestamp`: Unix epoch timestamp (`time.time()`).
  - `prev_hash`: 64-character SHA-256 hex string pointing to the previous block.
  - `body`: Payload data (string).
  - `hash`: Current block's SHA-256 fingerprint.
- **Collision-Resistant Hashing:** Uses delimited serialization (`f"{index}:{timestamp}:{prev_hash}:{body}"`) to prevent canonical serialization attacks.
- **Dual Hash Verification:** Encapsulates both stored `self.hash` and dynamic `compute_hash()` to catch in-memory data tampering.
- **Genesis Block Sentinel:** Uses a standard 64-character zero string (`"0" * 64`) for the origin block.

### 2. `Blockchain` Container (`blockchain.py`)
- **Automated Genesis Seeding:** Initializes with a valid Genesis Block at height 0 upon instantiation.
- **Dynamic Array Backing:** Utilizes Python lists for $O(1)$ amortized block addition and $O(1)$ tip inspection (`self.chain[-1]`).
- **Chain-Level Factory Method:** `add_block(body)` automatically extracts `prev_hash` from the tip, increments `index`, stamps current time, and appends the new block.
- **Multi-Rule Audit (`is_chain_valid()`):**
  - **Rule 0 (Genesis Verification):** Verifies Genesis index is 0, `prev_hash` is 64 zeros, and data is intact.
  - **Rule 1 (Internal Integrity):** Ensures every block's payload has not been modified (`hash == compute_hash()`).
  - **Rule 2 (Linkage Integrity):** Ensures every block's `prev_hash` strictly equals the preceding block's `hash`.
  - **Rule 3 (Sequence Integrity):** Ensures block indices increase sequentially without gaps.

### 3. Verification & Attack Simulations
Built-in test suites demonstrate three security scenarios:
- **Scenario 1 (Naive Tampering):** Modifying a block's body in memory causes immediate audit failure on Rule 1.
- **Scenario 2 (Clever Attacker):** Attacker modifies body and re-computes that block's hash. Fails on Rule 2 because the downstream block's `prev_hash` exposes the break.
- **Scenario 3 (Cascading Rewrite):** Attacker rewrites all subsequent hashes. Explains why cryptographic hashing alone is vulnerable to microsecond rewrites, demonstrating the necessity of Proof of Work.

---

## 🛠️ Usage & Verification

Ensure you have Python 3 installed. No external packages required (`hashlib` and `time` are standard library modules).

```bash
# Run Block tamper-detection tests
python block.py

# Run Blockchain validation and attack simulations
python blockchain.py
```

---

## 🗺️ Roadmap & Future Architecture

1. **Consensus Mechanism (Proof of Work)**
   - Add `nonce` and dynamic `difficulty` to `Block`.
   - Implement `mine_block()` requiring leading zeros on block hashes.
   - Dynamic difficulty adjustment based on block timestamps to keep block time consistent.
   - Longest-chain rule (Nakamoto consensus) to resolve forks.

2. **Ledger & Structured Transactions**
   - Replace raw string bodies with structured `Transaction` objects (sender, receiver, amount).
   - Mempool (transaction pool) for unconfirmed transactions.
   - Balance tracking (Account-based or UTXO model).
   - Double-spending prevention and validation rules.

3. **Cryptographic Identity & Digital Signatures**
   - Private/Public key pair generation (ECDSA / secp256k1).
   - Digital signature verification so only account owners can authorize transactions.

4. **Peer-to-Peer (P2P) Networking**
   - Socket/HTTP-based node communication.
   - Node discovery and gossip protocol.
   - Chain synchronization across multiple independent nodes.
