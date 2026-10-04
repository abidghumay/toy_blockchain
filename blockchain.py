from block import Block
from transaction import Transaction


class Blockchain:
    """
    Manages the sequential chain of blocks, pending transactions (mempool),
    account balances, and dynamic mining rewards with halving.
    """

    def __init__(self, max_block_transactions: int = 5, halving_interval_txs: int = 10):
        self.chain: list[Block] = []
        self.pending_transactions: list[Transaction] = []  # The Mempool
        self.max_block_transactions: int = max_block_transactions  # Max 1 Coinbase + 4 User Txs
        self.initial_mining_reward: float = 50.0
        self.halving_interval_txs: int = halving_interval_txs  # Halves every 10 confirmed txs
        self.create_genesis_block()

    def create_genesis_block(self):
        """Creates Block #0 with an initial system mint."""
        genesis_tx = Transaction("COINBASE", "Genesis_Miner", 50.0)
        genesis_block = Block(
            index=0,
            prev_hash="0" * 64,
            transactions=[genesis_tx]
        )
        self.chain.append(genesis_block)

    def get_latest_block(self) -> Block:
        """Returns the current tip of the blockchain."""
        return self.chain[-1]

    def get_total_confirmed_transactions(self) -> int:
        """Counts total transactions across all confirmed blocks in the chain."""
        return sum(len(b.transactions) for b in self.chain)

    def calculate_mining_reward(self) -> float:
        """
        Calculates block subsidy with the 10-tx halving schedule:
        halvings = total_confirmed_txs // halving_interval_txs
        reward = initial_reward / (2 ** halvings)
        """
        total_txs = self.get_total_confirmed_transactions()
        halvings = total_txs // self.halving_interval_txs
        return self.initial_mining_reward / (2 ** halvings)

    def get_balance(self, address: str) -> float:
        """
        Calculates current confirmed balance for an address by scanning all blocks.
        """
        balance = 0.0
        for block in self.chain:
            for tx in block.transactions:
                if tx.receiver == address:
                    balance += tx.amount
                if tx.sender == address:
                    balance -= tx.amount
        return balance

    def get_pending_outgoing(self, address: str) -> float:
        """
        Sums all coins already promised in unmined pending transactions for an address.
        Prevents mempool double-spending before blocks are mined.
        """
        return sum(tx.amount for tx in self.pending_transactions if tx.sender == address)

    def create_transaction(self, sender: str, receiver: str, amount: float) -> tuple[bool, str]:
        """
        Validates transfer and adds transaction to the Mempool.
        """
        tx = Transaction(sender, receiver, amount)
        valid, msg = tx.is_valid()
        if not valid:
            return False, f"Rejected: {msg}"

        # Account balance validation (including unconfirmed mempool commitments)
        confirmed_balance = self.get_balance(sender)
        pending_outgoing = self.get_pending_outgoing(sender)
        available_balance = confirmed_balance - pending_outgoing

        if available_balance < amount:
            return (
                False,
                f"Rejected: Insufficient funds for '{sender}'. "
                f"Confirmed: {confirmed_balance}, Pending Outgoing: {pending_outgoing}, "
                f"Available: {available_balance}, Attempted: {amount}"
            )

        self.pending_transactions.append(tx)
        return True, f"Transaction added to Mempool (TxID: {tx.tx_id[:8]}...)"

    def mine_pending_transactions(self, miner_address: str) -> Block:
        """
        Takes up to (max_block_transactions - 1) transactions from the mempool,
        prepends the Coinbase reward transaction, and seals them into a new block.
        Any excess transactions remain in the mempool for subsequent blocks.
        """
        # 1. Calculate current reward under the halving policy
        reward = self.calculate_mining_reward()
        coinbase_tx = Transaction("COINBASE", miner_address, reward)

        # 2. Slice batch from Mempool respecting block capacity
        max_user_txs = self.max_block_transactions - 1
        batch_user_txs = self.pending_transactions[:max_user_txs]

        # Remaining transactions stay in the waiting lounge
        self.pending_transactions = self.pending_transactions[max_user_txs:]

        # Block payload: Slot 0 is Coinbase, followed by user transactions
        block_transactions = [coinbase_tx] + batch_user_txs

        # 3. Create and append the new block
        prev_block = self.get_latest_block()
        new_block = Block(
            index=prev_block.index + 1,
            prev_hash=prev_block.hash,
            transactions=block_transactions
        )
        self.chain.append(new_block)
        return new_block

    def is_chain_valid(self) -> tuple[bool, str]:
        """
        Audits the full blockchain:
        1. Genesis integrity.
        2. Block internal hash integrity.
        3. Block linkage integrity.
        4. Block size limit (cannot exceed max_block_transactions).
        5. Transaction internal integrity (all tx_ids match computed hashes).
        6. Coinbase requirement (slot 0 must be COINBASE).
        """
        genesis = self.chain[0]
        if genesis.index != 0 or genesis.prev_hash != "0" * 64:
            return False, "Genesis block header is invalid."
        if genesis.hash != genesis.compute_hash():
            return False, "Genesis block data tampered with."

        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.hash != current.compute_hash():
                return False, f"Internal hash check failed at Block #{current.index}."

            if current.prev_hash != previous.hash:
                return False, f"Linkage check failed between Block #{previous.index} and Block #{current.index}."

            if current.index != previous.index + 1:
                return False, f"Sequence error at Block #{current.index}."

            if len(current.transactions) > self.max_block_transactions:
                return False, f"Block #{current.index} exceeds max capacity of {self.max_block_transactions}."

            if current.transactions[0].sender != "COINBASE":
                return False, f"Block #{current.index} slot 0 is not a valid COINBASE transaction."

            for tx in current.transactions:
                if tx.tx_id != tx.compute_hash():
                    return False, f"Transaction '{tx.tx_id[:8]}...' in Block #{current.index} is corrupt."

        return True, "Blockchain and all transactions are 100% valid."


if __name__ == "__main__":
    print("==================================================")
    print("   TESTING LEDGER, MEMPOOL & 10-TX HALVING")
    print("==================================================\n")

    # Halve every 10 transactions, Max 5 transactions per block (1 Coinbase + 4 User)
    bc = Blockchain(max_block_transactions=5, halving_interval_txs=10)

    print(f"Genesis confirmed. Genesis Miner balance: {bc.get_balance('Genesis_Miner')} coins.\n")

    print("--- Step 1: Miner1 Mines Block #1 ---")
    print(f"Current Mining Reward: {bc.calculate_mining_reward()} coins.")
    b1 = bc.mine_pending_transactions("Miner1")
    print(f"Mined {b1}")
    print(f"Miner1 balance: {bc.get_balance('Miner1')} coins.\n")

    print("--- Step 2: Miner1 Funds Alice and Bob ---")
    ok, msg = bc.create_transaction("Miner1", "Alice", 25.0)
    print(f"Tx 1: {msg}")
    ok, msg = bc.create_transaction("Miner1", "Bob", 15.0)
    print(f"Tx 2: {msg}")

    print(f"Mempool size: {len(bc.pending_transactions)} pending.")
    b2 = bc.mine_pending_transactions("Miner2")
    print(f"Mined {b2} by Miner2.")
    print(f"Balances: Alice={bc.get_balance('Alice')}, Bob={bc.get_balance('Bob')}, Miner1={bc.get_balance('Miner1')}, Miner2={bc.get_balance('Miner2')}\n")

    print("--- Step 3: Testing Insufficient Balance Rejection ---")
    print(">>> Alice attempts to send 100.0 coins to Charlie (She only has 25.0)...")
    ok, msg = bc.create_transaction("Alice", "Charlie", 100.0)
    print(f"Result: Success={ok} | {msg}\n")

    print("--- Step 4: Testing Mempool Capacity (Option B: Max 4 User Txs per block) ---")
    print(">>> Submitting 6 transactions into the Mempool...")
    bc.create_transaction("Alice", "Bob", 2.0)
    bc.create_transaction("Alice", "Bob", 2.0)
    bc.create_transaction("Bob", "Charlie", 1.0)
    bc.create_transaction("Bob", "Charlie", 1.0)
    bc.create_transaction("Miner2", "Charlie", 5.0)
    bc.create_transaction("Miner2", "Alice", 5.0)
    print(f"Mempool now has: {len(bc.pending_transactions)} transactions.")

    print("\n>>> Mining Block #3...")
    b3 = bc.mine_pending_transactions("Miner1")
    print(f"Mined {b3}: Contained {len(b3.transactions)} transactions (1 Coinbase + 4 User).")
    print(f"Remaining transactions waiting in Mempool: {len(bc.pending_transactions)}!")

    print("\n--- Step 5: Observing the 10-Transaction Halving ---")
    print(f"Total confirmed transactions so far: {bc.get_total_confirmed_transactions()}")
    print(f"Mining reward before reaching 10 txs: {bc.calculate_mining_reward()} coins.")

    print("\n>>> Mining Block #4 with the remaining 2 transactions...")
    b4 = bc.mine_pending_transactions("Miner1")
    print(f"Mined {b4}")
    total_txs = bc.get_total_confirmed_transactions()
    print(f"Total confirmed transactions now: {total_txs}")
    print(f">>> HALVING TRIGGERED! New Mining Reward: {bc.calculate_mining_reward()} coins! (Halved from 50.0 to 25.0)")

    print("\n--- Final Integrity Audit ---")
    valid, audit_msg = bc.is_chain_valid()
    print(f"Chain Valid: {valid}")
    print(f"Audit: {audit_msg}")
