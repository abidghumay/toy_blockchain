import json
import hashlib
from dataclasses import dataclass,field
@dataclass(frozen=True)  # making the transaction immutable
class Transaction:
    sender: str
    receiver: str
    amount: int
    nonce: int
    tx_id: str =field(init=False)

    def __post_init__(self): # to store the tx_id as an attribute
        if not self.is_valid():
            raise ValueError("invalid transaction")
        object.__setattr__(self, "tx_id", self.compute_hash())
    
    def is_valid(self) -> bool:  # basic transaction validation
        if type(self.amount) is not int :
            return False
        if type(self.sender) is not str or type(self.receiver) is not str :
            return False
        if type(self.nonce) is not int :
            return False
        if self.sender.strip() == "" or self.receiver.strip()=="":
            return False
        if self.sender == self.receiver :
            return False
        if self.amount <=0 :
            return False
        if self.nonce < 0 :
            return False
        return True

    def to_dict(self) -> dict: # converting a transaction to a dictionary for later hash
        data ={
            "sender": self.sender,
            "receiver":self.receiver,
            "amount": self.amount,
            "nonce":self.nonce
        }
        return data

    def serialization(self) -> bytes: #converting to bytes for sha-256 input
        data = self.to_dict()
        serialized= json.dumps(
           data,
           sort_keys= True,
           separators=(",",":") 
        )
        return serialized.encode("utf-8")

    def compute_hash(self) -> str: #compute hash
        data = self.serialization()
        return hashlib.sha256(data).hexdigest()