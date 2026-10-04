import hashlib
import time


class Block:

    # Represents a single block in the blockchain.
    

    def __init__(self, index: int, prev_hash: str, body: str, timestamp: float = None):
        self.index = index
        self.prev_hash = prev_hash
        self.body = body
        # If timestamp is not provided, record the current time (seconds since epoch)
        self.timestamp = timestamp if timestamp is not None else time.time()
        # Compute and store the initial hash of this block
        self.hash = self.compute_hash()

    def compute_hash(self) -> str:
        
       # Calculates SHA-256 hash across all block fields.
        #Uses colon delimiters to avoid field boundary collisions.
        
        block_string = f"{self.index}:{self.timestamp}:{self.prev_hash}:{self.body}"
        return hashlib.sha256(block_string.encode("utf-8")).hexdigest()

    def __repr__(self) -> str:
        return (
            f"Block(index={self.index}, "
            f"prev_hash='{self.prev_hash[:8]}...', "
            f"hash='{self.hash[:8]}...', "
            f"body='{self.body}')"
        )


if __name__ == "__main__":
    print("=== 1. Creating Genesis Block ===")
    genesis = Block(index=0, prev_hash="0" * 64, body="Genesis Block Payload")
    print(f"Genesis created:")
    print(f"  Index:     {genesis.index}")
    print(f"  Timestamp: {genesis.timestamp}")
    print(f"  Prev Hash: {genesis.prev_hash}")
    print(f"  Body:      {genesis.body}")
    print(f"  Hash:      {genesis.hash}\n")

    print("=== 2. Creating Block 1 (Linked to Genesis) ===")
    block_1 = Block(index=1, prev_hash=genesis.hash, body="Alice sent 5 BTC to Bob")
    print(f"Block 1 created:")
    print(f"  Index:     {block_1.index}")
    print(f"  Prev Hash: {block_1.prev_hash}")
    print(f"  Body:      {block_1.body}")
    print(f"  Hash:      {block_1.hash}\n")

    print("=== 3. Testing Tamper Detection ===")
    print(f"Original stored hash:   {block_1.hash}")
    print(f"Original computed hash: {block_1.compute_hash()}")
    print(f"Integrity check:        {'VALID' if block_1.hash == block_1.compute_hash() else 'CORRUPT'}\n")

    # Attacker tampers with body
    print(">>> Simulating attacker tampering with block_1.body: 'Alice sent 500 BTC to Mallory'...")
    block_1.body = "Alice sent 500 BTC to Mallory"

    print(f"Stored hash:            {block_1.hash}")
    print(f"Re-computed hash:       {block_1.compute_hash()}")
    print(f"Integrity check:        {'VALID' if block_1.hash == block_1.compute_hash() else 'CORRUPT'}")
