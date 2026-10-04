import hashlib
import time


class Transaction:
    """
    Represents an account-based transfer of coins between two parties.
    """

    def __init__(self, sender: str, receiver: str, amount: float, timestamp: float = None):
        self.sender = sender
        self.receiver = receiver
        self.amount = amount
        self.timestamp = timestamp if timestamp is not None else time.time()
        self.tx_id = self.compute_hash()

    def compute_hash(self) -> str:
        """
        Cryptographic fingerprint of this transaction.
        Even if sender, receiver, and amount are identical, timestamp ensures unique tx_id.
        """
        tx_string = f"{self.sender}:{self.receiver}:{self.amount}:{self.timestamp}"
        return hashlib.sha256(tx_string.encode("utf-8")).hexdigest()

    def is_valid(self) -> tuple[bool, str]:
        """
        Basic structural validation of the transaction.
        """
        if self.amount <= 0:
            return False, "Transaction amount must be strictly greater than 0."

        if not self.receiver:
            return False, "Transaction must specify a valid receiver."

        # A Coinbase transaction has no sender (minted by the system)
        if self.sender == "COINBASE":
            return True, "Valid Coinbase transaction."

        if not self.sender:
            return False, "Regular transactions must specify a valid sender."

        if self.sender == self.receiver:
            return False, "Sender cannot transfer coins to themselves."

        return True, "Transaction is structurally valid."

    def __repr__(self) -> str:
        if self.sender == "COINBASE":
            return f"Tx[COINBASE -> {self.receiver}: {self.amount} coins (tx_id: {self.tx_id[:8]}...)]"
        return f"Tx[{self.sender} -> {self.receiver}: {self.amount} coins (tx_id: {self.tx_id[:8]}...)]"


if __name__ == "__main__":
    print("=== Testing Transaction Class ===")
    tx1 = Transaction("Alice", "Bob", 10.0)
    print(f"Created: {tx1}")
    print(f"Full TxID: {tx1.tx_id}")
    valid, reason = tx1.is_valid()
    print(f"Validity: {valid} ({reason})\n")

    print("=== Testing Coinbase Transaction ===")
    coinbase = Transaction("COINBASE", "Miner1", 50.0)
    print(f"Created: {coinbase}")
    valid, reason = coinbase.is_valid()
    print(f"Validity: {valid} ({reason})\n")

    print("=== Testing Invalid Transaction (Negative Amount) ===")
    bad_tx = Transaction("Alice", "Bob", -5.0)
    valid, reason = bad_tx.is_valid()
    print(f"Validity: {valid} ({reason})")
