import hashlib
import time
from transaction import Transaction


class Block:
    """
    Represents a single block in the blockchain containing a list of transactions.
    """

    def __init__(
        self,
        index: int,
        prev_hash: str,
        transactions: list[Transaction],
        timestamp: float = None
    ):
        self.index = index
        self.prev_hash = prev_hash
        self.transactions = transactions
        self.timestamp = timestamp if timestamp is not None else time.time()
        self.hash = self.compute_hash()

    def compute_hash(self) -> str:
        """
        Calculates SHA-256 hash across index, timestamp, prev_hash, and all transaction IDs.
        Uses colon delimiters and transaction hashes to guarantee deterministic output.
        """
        # Deterministically extract and join all transaction IDs
        tx_data = ":".join(tx.tx_id for tx in self.transactions)
        block_string = f"{self.index}:{self.timestamp}:{self.prev_hash}:{tx_data}"
        return hashlib.sha256(block_string.encode("utf-8")).hexdigest()

    def __repr__(self) -> str:
        return (
            f"Block(index={self.index}, "
            f"prev_hash='{self.prev_hash[:8]}...', "
            f"hash='{self.hash[:8]}...', "
            f"tx_count={len(self.transactions)})"
        )


if __name__ == "__main__":
    print("=== Testing Block with Transactions ===")
    genesis_tx = Transaction("COINBASE", "Satoshi", 50.0)
    genesis_block = Block(
        index=0,
        prev_hash="0" * 64,
        transactions=[genesis_tx]
    )
    print(f"Genesis Block: {genesis_block}")
    print(f"Genesis Hash:  {genesis_block.hash}\n")

    tx1 = Transaction("Satoshi", "Hal_Finney", 10.0)
    tx2 = Transaction("COINBASE", "Miner2", 50.0)
    block_1 = Block(
        index=1,
        prev_hash=genesis_block.hash,
        transactions=[tx2, tx1]
    )
    print(f"Block 1: {block_1}")
    print(f"Block 1 Hash: {block_1.hash}")
    print(f"Integrity check: {'VALID' if block_1.hash == block_1.compute_hash() else 'CORRUPT'}\n")

    # Tampering test: Attacker alters transaction amount inside block
    print(">>> Simulating attacker mutating tx1.amount from 10.0 to 1000.0...")
    tx1.amount = 1000.0
    tx1.tx_id = tx1.compute_hash()  # Attacker recomputes tx_id

    print(f"Block 1 stored hash:   {block_1.hash}")
    print(f"Block 1 computed hash: {block_1.compute_hash()}")
    print(f"Integrity check:       {'VALID' if block_1.hash == block_1.compute_hash() else 'CORRUPT'}")
