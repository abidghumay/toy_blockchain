from dataclasses import dataclass,field
from transaction import Transaction
import json
import hashlib
@dataclass(frozen=True)
class Block :
    index :int
    previous_hash :str
    timestamp: int
    transactions: tuple[Transaction,...]
    block_hash: str =field(init=False)

    def __post_init__(self):
        if not self.is_valid():
            raise ValueError("invalid block")
        object.__setattr__(self, "block_hash", self.compute_hash())
            
    def is_valid(self)-> bool:
        if type(self.index) is not int:
            return False
        if self.index <0:
            return False
        if type(self.timestamp) is not int :
            return False
        if self.timestamp <0:
            return False
        if type(self.previous_hash) is not str:
            return False
        if len(self.previous_hash) != 64:
            return False
        for ch in self.previous_hash:
            if ch not in "0123456789abcdef":
                return False
        if type(self.transactions) is not tuple:
            return False
        seen = set()   #we are putting tx_ids in a set to see if theres a duplicate tx in a block
        for tx in self.transactions:
            
            if type(tx) is not Transaction:
                return False
            if not tx.is_valid():
                return False
            if not tx.tx_id == tx.compute_hash():
                return False
            if tx.tx_id in seen :
                return False
            seen.add(tx.tx_id)

        return True

    def to_dict(self) -> dict:
        tx_ids=[]
        for tx in self.transactions:
            tx_ids.append(tx.tx_id)
        data ={
            "index": self.index,
            "previous_hash":self.previous_hash,
            "timestamp":self.timestamp,
            "transactions":tx_ids
        } 
        return data

    def serialization(self) -> bytes:
        data= self.to_dict()
        serialized= json.dumps(
            data,
            sort_keys= True,
            separators=(",",":") 
        )
        return serialized.encode("utf-8")

    def compute_hash(self)-> str:
        data= self.serialization()
        return hashlib.sha256(data).hexdigest()


        
        
    


    