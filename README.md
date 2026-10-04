# Bwokchain - Python Blockchain from Scratch

An educational, dependency-free blockchain written completely from scratch in Python. Designed to understand blockchain internals, cryptographic tamper-evidence, chain coordination, mempools, and consensus rules from first principles.

---

## 🚀 Current Features

### 1. `Transaction` Engine (`transaction.py`)
- **Fields:** `sender`, `receiver`, `amount`, `timestamp`, `tx_id`.
- **Coinbase Minting:** Special `COINBASE` transactions introduce newly minted currency without deducting from any sender.
- **Cryptographic Fingerprint:** Unique `tx_id` computed via SHA-256 over `(sender, receiver, amount, timestamp)`.
- **Validation:** Enforces strictly positive amounts, valid addresses, and rejects self-transfers.

### 2. `Block` Structure (`block.py`)
- **Metadata Fields:** `index`, `timestamp`, `prev_hash`, `transactions: list[Transaction]`, and `hash`.
- **Deterministic Hashing:** Extracts each transaction's `tx_id` and hashes with `:` delimiters, ensuring block hashes are completely independent of Python object RAM addresses.
- **Tamper Detection:** Modifying any transaction inside a block immediately cascades to invalidate the block's hash.

### 3. `Blockchain` Ledger & Economics (`blockchain.py`)
- **Mempool (The Waiting Room):** Holds unconfirmed transactions submitted by users.
- **Block Capacity Limits:** Enforces a maximum block capacity (e.g., 5 total: 1 Coinbase + up to 4 user transfers). Excess transactions remain in the mempool waiting for future blocks.
- **10-Transaction Halving Monetary Policy:**
  - Starts with an initial block reward of 50.0 coins.
  - Automatically halves the block subsidy every 10 confirmed transactions:
    $$\text{reward} = \frac{50.0}{2^{\lfloor \text{total\_txs} / 10 \rfloor}}$$
- **Account Balance Tracking:** Scans historical blocks to compute confirmed balances and prevents both overdrafts and mempool double-spends.
- **Comprehensive Multi-Rule Audit:**
  - Genesis validity (index 0, 64-zero header, intact hash).
  - Internal block hash integrity (`hash == compute_hash()`).
  - Linkage integrity (`current.prev_hash == previous.hash`).
  - Block capacity enforcement.
  - Transaction fingerprint verification for every transaction in history.
  - Coinbase placement (slot 0 reserved for the miner).

---

## 🛠️ Usage & Verification

Ensure you have Python 3 installed. No external packages required.

```bash
# Test Transaction hashing and structural validation
python transaction.py

# Test Block transaction serialization and tamper-detection
python block.py

# Run full Ledger, Mempool capacity, and 10-Tx Halving simulation
python blockchain.py
```

---

## 🗺️ Roadmap & Future Architecture

1. **Consensus Mechanism (Proof of Work)**
   - Add `nonce` and dynamic `difficulty` target to `Block`.
   - Implement `mine_block()` requiring hashes with leading zeros (e.g. `0000...`).
   - Eliminate the microsecond cascading history rewrite vulnerability.
   - Longest-chain rule (Nakamoto consensus) to resolve forks between miners.

2. **Cryptographic Identity & Digital Signatures**
   - Private/Public key pair generation (ECDSA / secp256k1).
   - Digital signature verification so only account private key holders can sign transactions.

3. **Peer-to-Peer (P2P) Networking**
   - Socket/HTTP-based node communication.
   - Node discovery and gossip protocol.
   - Chain synchronization across multiple independent nodes.
