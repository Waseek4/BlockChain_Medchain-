import hashlib
import json
import time


class Block:
    def __init__(self, index, previous_hash, timestamp, data, nonce=0):
        self.index = index
        self.previous_hash = previous_hash
        self.timestamp = timestamp
        self.data = data
        self.nonce = nonce
        self.hash = self.compute_hash()

    def compute_hash(self):
        block_string = json.dumps(
            {
                "index": self.index,
                "previous_hash": self.previous_hash,
                "timestamp": self.timestamp,
                "data": self.data,
                "nonce": self.nonce,
            },
            sort_keys=True,
        )
        return hashlib.sha256(block_string.encode()).hexdigest()

    def to_dict(self):
        return {
            "index": self.index,
            "previous_hash": self.previous_hash,
            "timestamp": self.timestamp,
            "data": self.data,
            "nonce": self.nonce,
            "hash": self.hash,
        }

    def __repr__(self):
        return f"Block(index={self.index}, hash={self.hash[:12]}..., nonce={self.nonce})"


class Blockchain:
    def __init__(self, difficulty=4):
        self.difficulty = difficulty
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        genesis = Block(0, "0", time.time(), "Genesis Block")
        genesis.hash = self.proof_of_work(genesis)
        return genesis

    @property
    def last_block(self):
        return self.chain[-1]

    def proof_of_work(self, block):
        # Increment the nonce until the hash meets the difficulty target.
        target = "0" * self.difficulty
        block.nonce = 0
        computed = block.compute_hash()
        while not computed.startswith(target):
            block.nonce += 1
            computed = block.compute_hash()
        return computed

    def add_block(self, data):
        new_block = Block(
            index=self.last_block.index + 1,
            previous_hash=self.last_block.hash,
            timestamp=time.time(),
            data=data,
        )
        new_block.hash = self.proof_of_work(new_block)
        self.chain.append(new_block)
        return new_block

    def is_valid_chain(self, chain=None):
        chain = chain if chain is not None else self.chain
        target = "0" * self.difficulty
        for i, block in enumerate(chain):
            if block.hash != block.compute_hash():
                return False
            if not block.hash.startswith(target):
                return False
            if i > 0 and block.previous_hash != chain[i - 1].hash:
                return False
        return True

    def resolve_conflicts(self, other_chains):
        # Longest valid chain wins.
        new_chain = None
        max_length = len(self.chain)
        for candidate in other_chains:
            if len(candidate) > max_length and self.is_valid_chain(candidate):
                max_length = len(candidate)
                new_chain = candidate
        if new_chain is not None:
            self.chain = new_chain
            return True
        return False

    def to_list(self):
        return [b.to_dict() for b in self.chain]


if __name__ == "__main__":
    print("Creating Healthcare blockchain (difficulty = 4)...\n")
    hospital_chain = Blockchain(difficulty=4)

    records = [
        {"action": "add", "patient_id": 101, "provider": "Dr_Smith",
         "summary": "Initial consultation - hypertension"},
        {"action": "add", "patient_id": 102, "provider": "Dr_Jones",
         "summary": "Blood test results uploaded"},
        {"action": "transfer", "patient_id": 101,
         "from": "Dr_Smith", "to": "Cardiology_Dept"},
    ]

    for rec in records:
        t0 = time.time()
        block = hospital_chain.add_block(rec)
        print(f"Mined block #{block.index} in {time.time() - t0:.3f}s (nonce={block.nonce})")
        print(f"   hash: {block.hash}\n")

    print("Chain valid? ", hospital_chain.is_valid_chain())

    print("\nTampering with block #1 data...")
    hospital_chain.chain[1].data = {"action": "add", "patient_id": 999, "provider": "Attacker"}
    print("Chain valid after tamper? ", hospital_chain.is_valid_chain())

    print("\nDemonstrating longest-chain consensus...")
    fresh = Blockchain(difficulty=4)
    longer = Blockchain(difficulty=4)
    for rec in records:
        longer.add_block(rec)
    longer.add_block({"action": "add", "patient_id": 103, "provider": "Dr_Lee", "summary": "X-ray"})
    replaced = fresh.resolve_conflicts([longer.chain])
    print(f"Local chain replaced by longer peer chain? {replaced} (new length = {len(fresh.chain)})")
