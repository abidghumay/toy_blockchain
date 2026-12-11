# Bwokchain — Blockchain from Scratch

Bwokchain is an educational blockchain and cryptocurrency implementation built from scratch in Python.

The primary objective is to understand the fundamental principles behind blockchain technology by designing and implementing its components independently, without relying on existing blockchain frameworks.

The project will gradually evolve from a basic transaction system into a decentralized blockchain with its own native cryptocurrency, **BWK**.

## Project Objectives

- Understand blockchain technology from first principles.
- Design and implement a native digital currency.
- Explore cryptographic hashing and deterministic serialization.
- Implement transaction validation and replay protection.
- Build a distributed ledger and peer-to-peer network.
- Implement and investigate consensus mechanisms.
- Understand blockchain vulnerabilities through adversarial testing.

## Technology Stack

- **Language:** Python
- **Cryptographic hashing:** SHA-256
- **Serialization:** JSON
- **Object modeling:** Python dataclasses
- **Currency representation:** Fixed-point integer arithmetic

The current implementation uses only Python standard library modules.

## Project Structure

```text
toy_blockchain/
├── currency.py
├── transaction.py
└── README.md
```

Additional modules will be introduced as development progresses.

## Current Implementation

### 1. Currency System — `currency.py`

BWK is the native currency of Bwokchain.

To avoid floating-point precision errors, all monetary values are internally represented using integers.

The smallest denomination is called an **atom**.

```text
1 BWK = 100,000,000 atoms
```

BWK supports eight decimal places.

| BWK | Atoms |
|---:|---:|
| 1 | 100000000 |
| 0.5 | 50000000 |
| 0.01 | 1000000 |
| 0.00000001 | 1 |

The currency module provides two conversion functions:

- `to_atoms()` — Converts a human-readable currency string into integer atoms.
- `from_atoms()` — Converts integer atoms into a human-readable BWK string.

Using integer arithmetic ensures exact monetary calculations and avoids floating-point rounding errors.

### 2. Transaction System — `transaction.py`

A transaction represents an instruction to transfer currency from one account to another.

Each transaction contains the following attributes:

| Attribute | Type | Description |
|---|---|---|
| `sender` | `str` | Sender's account |
| `receiver` | `str` | Receiver's account |
| `amount` | `int` | Transfer amount in atoms |
| `nonce` | `int` | Sender's transaction sequence number |
| `tx_id` | `str` | SHA-256 transaction identifier |

#### Intrinsic Transaction Validation

Transactions are validated during initialization.

The current validation rules are:

- Sender and receiver must be strings.
- Sender and receiver cannot be empty or whitespace-only.
- Self-transactions are prohibited.
- Transaction amounts must be strictly positive integers.
- Transaction nonces must be nonnegative integers.
- Boolean and floating-point amounts are rejected.

Invalid transactions raise a `ValueError`.

Balance verification and nonce sequence verification will be handled separately by the ledger.

#### Transaction Nonce

Each account will maintain an independent sequential transaction nonce.

Nonces are intended to:

- Distinguish otherwise identical transactions.
- Establish transaction ordering for individual accounts.
- Prevent transaction replay when enforced by the ledger.

Contextual nonce validation has not yet been implemented.

#### Deterministic Serialization

Transactions are converted into dictionaries and serialized into JSON using sorted keys and consistent separators.

The serialized JSON string is encoded into UTF-8 bytes.

This ensures that identical valid transaction data produces identical serialized bytes under the current serialization convention.

```text
Transaction Object
        |
        v
Python Dictionary
        |
        v
Deterministic JSON
        |
        v
UTF-8 Bytes
        |
        v
SHA-256 Hash
        |
        v
Transaction ID
```

#### Transaction Hashing

Each transaction receives a SHA-256 hash derived from its serialized contents.

The transaction identifier is calculated once during initialization and stored as `tx_id`.

The identifier itself is excluded from the hashed data to avoid a circular dependency.

#### Transaction Immutability

Transactions are implemented using frozen Python dataclasses.

```python
@dataclass(frozen=True)
```

This prevents ordinary modification of transaction attributes after creation and keeps the stored transaction identifier consistent with the transaction's contents.

Immutability is a software-level safeguard, not a substitute for cryptographic authentication.

## Usage Example

```python
from currency import to_atoms, from_atoms
from transaction import Transaction

tx = Transaction(
    sender="Abid",
    receiver="Bob",
    amount=to_atoms("2.5"),
    nonce=0
)

print(tx.to_dict())
print(tx.tx_id)
print(from_atoms(tx.amount))
print(tx.is_valid())
```

## Architectural Decisions

| Decision | Rationale |
|---|---|
| Account-based transaction model | Simpler balance and state management |
| Integer monetary representation | Avoid floating-point precision errors |
| Eight decimal places | Support small-denomination transactions |
| Sequential account nonces | Enable ordering and replay protection |
| SHA-256 hashing | Deterministic cryptographic identifiers |
| JSON serialization | Human-readable and straightforward to implement |
| Frozen dataclasses | Stable transaction objects |
| Separation of validation responsibilities | Keep transaction logic independent of ledger state |

## Development Roadmap

### Phase 1 — Currency and Transaction Foundations

- [x] Define native currency
- [x] Implement fixed-point currency representation
- [x] Implement currency conversion functions
- [x] Implement transaction structure
- [x] Implement intrinsic transaction validation
- [x] Introduce account nonces
- [x] Implement deterministic serialization
- [x] Implement SHA-256 transaction hashing
- [x] Implement transaction immutability

### Phase 2 — Blocks and Blockchain Structure

- [ ] Implement the Block class
- [ ] Group transactions into blocks
- [ ] Implement block hashing
- [ ] Link blocks using previous block hashes
- [ ] Define a deterministic genesis block
- [ ] Implement blockchain validation
- [ ] Explore Merkle trees

### Phase 3 — Ledger and Monetary Policy

- [ ] Implement account balances
- [ ] Implement transaction history
- [ ] Implement contextual transaction validation
- [ ] Enforce account nonce sequences
- [ ] Prevent overspending and replay attacks
- [ ] Implement a transaction mempool
- [ ] Define currency issuance and maximum supply
- [ ] Implement transaction fees and mining rewards

### Phase 4 — Cryptography and Wallets

- [ ] Understand asymmetric cryptography
- [ ] Implement public and private key management
- [ ] Implement wallet address generation
- [ ] Implement digital signatures
- [ ] Implement transaction signature verification

### Phase 5 — Mining and Consensus

- [ ] Implement Proof of Work
- [ ] Implement mining nonces
- [ ] Implement mining difficulty
- [ ] Implement difficulty adjustment
- [ ] Implement cumulative chainwork
- [ ] Handle competing chains and forks
- [ ] Explore alternative consensus mechanisms

### Phase 6 — Decentralization

- [ ] Implement blockchain nodes
- [ ] Implement peer-to-peer communication
- [ ] Implement peer discovery
- [ ] Implement transaction broadcasting
- [ ] Implement block broadcasting
- [ ] Implement blockchain synchronization
- [ ] Handle network delays and partitions

### Phase 7 — Security and Testing

- [ ] Implement automated unit tests
- [ ] Test double-spending scenarios
- [ ] Test transaction replay attacks
- [ ] Simulate Sybil attacks
- [ ] Simulate majority hash-power attacks
- [ ] Test blockchain tampering
- [ ] Test chain reorganizations

### Phase 8 — Complete Cryptocurrency System

- [ ] Persistent blockchain storage
- [ ] Command-line wallet
- [ ] Block explorer
- [ ] Multi-node local test network
- [ ] Technical documentation
- [ ] Performance benchmarking

## Current Limitations

Bwokchain is currently a transaction and currency foundation, not a functioning decentralized blockchain.

- Transactions are not authenticated using digital signatures.
- Account balances and nonce sequences are not yet enforced.
- Blocks and blockchain consensus have not yet been implemented in the rewritten version.
- Currency issuance and maximum supply remain undefined.
- Transaction hashes do not independently prove authorization or validity.
- Comprehensive automated testing has not yet been completed.

## Development Philosophy

Every component of this project follows a first-principles learning approach:

1. Identify the fundamental problem.
2. Explore possible solutions and their weaknesses.
3. Understand the underlying mathematical and computational concepts.
4. Design an appropriate solution.
5. Implement it independently.
6. Test correctness and investigate vulnerabilities.
7. Improve the implementation iteratively.

The objective is not merely to create another cryptocurrency, but to understand why blockchain mechanisms exist, how they work, what assumptions they depend on, and where they fail.

## Disclaimer

Bwokchain is an experimental educational project. It is not intended for production use, real financial transactions or investment purposes.

## Author

**Abid Hossain**

Computer Science and Engineering, BUET


