from block import Block


class Blockchain:
    
   # Manages the sequential chain of blocks and enforces integrity rules.
    

    def __init__(self):
        self.chain: list[Block] = []
        self.create_genesis_block()

    def create_genesis_block(self):
        #Creates the initial seed block at height 0.
        genesis_block = Block(
            index=0,
            prev_hash="0" * 64,
            body="Genesis Block - Origin of Chain"
        )
        self.chain.append(genesis_block)

    def get_latest_block(self) -> Block:
        #Returns the most recent block at the tip of the chain.
        return self.chain[-1]

    def add_block(self, body: str) -> Block:
        
       # Creates, links, and appends a new block containing the provided body data.
        
        prev_block = self.get_latest_block()
        new_block = Block(
            index=prev_block.index + 1,
            prev_hash=prev_block.hash,
            body=body
        )
        self.chain.append(new_block)
        return new_block

    def is_chain_valid(self) -> tuple[bool, str]:
        """
        Audits the entire chain from beginning to end.
        Checks:
        1. Genesis block validity.
        2. Internal block integrity (stored hash == re-computed hash).
        3. Chain linkage (current.prev_hash == previous.hash).
        4. Sequential indexing (current.index == previous.index + 1).
        """
        # Rule 0: Validate the Genesis Block
        genesis = self.chain[0]
        if genesis.index != 0:
            return False, "Genesis block index is not 0."
        if genesis.prev_hash != "0" * 64:
            return False, "Genesis block prev_hash is invalid."
        if genesis.hash != genesis.compute_hash():
            return False, "Genesis block data has been tampered with."

        # Audit every subsequent block
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            # Rule 1: Internal block integrity
            if current.hash != current.compute_hash():
                return (
                    False,
                    f"Internal integrity broken at Block #{current.index}: "
                    f"Stored hash '{current.hash[:10]}...' does not match computed hash '{current.compute_hash()[:10]}...'."
                )

            # Rule 2: Linkage integrity
            if current.prev_hash != previous.hash: 
                return (
                    False,
                    f"Linkage broken between Block #{previous.index} and Block #{current.index}: "
                    f"Block #{current.index} prev_hash '{current.prev_hash[:10]}...' does not match Block #{previous.index} hash '{previous.hash[:10]}...'."
                )

            # Rule 3: Sequence integrity
            if current.index != previous.index + 1:
                return (
                    False,
                    f"Sequence broken: Block #{current.index} does not follow Block #{previous.index} sequentially."
                )

        return True, "Chain is 100% valid and untampered."


if __name__ == "__main__":
    print("=== 1. Building a Blockchain ===")
    bc = Blockchain()
    bc.add_block("Alice sent 5 BTC to Bob")
    bc.add_block("Bob sent 2 BTC to Charlie")
    bc.add_block("Charlie sent 1 BTC to Dave")

    for b in bc.chain:
        print(f"[{b.index}] Hash: {b.hash[:12]}... | Prev: {b.prev_hash[:12]}... | Body: {b.body}")

    valid, reason = bc.is_chain_valid()
    print(f"\nInitial Chain Audit: {reason}\n")

    # Attack Scenario 1: Naive tampering
    print("=== 2. Attack Scenario 1: Naive Tampering ===")
    print("Modifying Block #1 body in-memory without changing its hash...")
    bc.chain[1].body = "Alice sent 500 BTC to Mallory"
    valid, reason = bc.is_chain_valid()
    print(f"Audit Result: Valid={valid}")
    print(f"Reason: {reason}\n")

    # Attack Scenario 2: Clever tampering (Recomputing block 1 hash)
    print("=== 3. Attack Scenario 2: Clever Tampering ===")
    print(" Attacker recomputes Block #1 hash so its internal check passes...")
    bc.chain[1].hash = bc.chain[1].compute_hash()
    print(f"Block #1 internal check: {bc.chain[1].hash == bc.chain[1].compute_hash()} (Passed internal check!)")
    valid, reason = bc.is_chain_valid()
    print(f"Audit Result: Valid={valid}")
    print(f"Reason: {reason}\n")

    # Attack Scenario 3: Cascading rewrite
    print("=== 4. Attack Scenario 3: Cascading Rewrite ===")
    print(" Attacker re-links Block #2 to point to new Block #1 and recomputes all downstream hashes...")
    bc.chain[2].prev_hash = bc.chain[1].hash
    bc.chain[2].hash = bc.chain[2].compute_hash()
    bc.chain[3].prev_hash = bc.chain[2].hash
    bc.chain[3].hash = bc.chain[3].compute_hash()

    valid, reason = bc.is_chain_valid()
    print(f"Audit Result: Valid={valid}")
    print(f"Reason: {reason}")
    print("NOTE: The attacker succeeded because rewriting hashes in memory took 0.0001 seconds!")
