import json
import os

from dotenv import load_dotenv
from web3 import Web3

load_dotenv()

RPC_URL = os.getenv("SEPOLIA_RPC_URL")
PRIVATE_KEY = os.getenv("PRIVATE_KEY")
SECOND_PRIVATE_KEY = os.getenv("SECOND_PRIVATE_KEY")
CONTRACT_ADDRESS = os.getenv("CONTRACT_ADDRESS")

with open("abi.json", "r", encoding="utf-8") as f:
    ABI = json.load(f)


def get_account(private_key):
    return w3.eth.account.from_key(private_key)


def send_tx(function_call, sender_account):
    nonce = w3.eth.get_transaction_count(sender_account.address)
    tx = function_call.build_transaction({
        "chainId": 11155111,
        "from": sender_account.address,
        "nonce": nonce,
        "gas": 300_000,
        "maxFeePerGas": w3.to_wei("30", "gwei"),
        "maxPriorityFeePerGas": w3.to_wei("2", "gwei"),
    })
    signed = sender_account.sign_transaction(tx)
    tx_hash = w3.eth.send_raw_transaction(signed.raw_transaction)
    print(f"   tx sent: {tx_hash.hex()}")
    receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    print(f"   confirmed in block {receipt.blockNumber} "
          f"(status={'success' if receipt.status == 1 else 'FAILED'})")
    return receipt


def main():
    global w3
    w3 = Web3(Web3.HTTPProvider(RPC_URL))
    assert w3.is_connected(), "Could not connect to the Sepolia RPC endpoint."
    print(f"Connected to Sepolia. Latest block: {w3.eth.block_number}\n")

    contract = w3.eth.contract(address=Web3.to_checksum_address(CONTRACT_ADDRESS), abi=ABI)

    provider1 = get_account(PRIVATE_KEY)
    provider2 = get_account(SECOND_PRIVATE_KEY)
    print(f"Provider 1 (owner)     : {provider1.address}")
    print(f"Provider 2 (recipient) : {provider2.address}\n")

    if not contract.functions.isAuthorized(provider2.address).call():
        print("Authorising Provider 2 ...")
        send_tx(contract.functions.authorizeProvider(provider2.address), provider1)
        print()

    print("Adding a new patient record ...")
    send_tx(contract.functions.addRecord("Patient-Alpha", "QmExampleIpfsHashOfEncryptedRecord123"), provider1)
    record_id = contract.functions.totalRecords().call()
    print(f"   New record id = {record_id}")
    print(f"   totalRecords  = {record_id}\n")

    print(f"Transferring record {record_id} to Provider 2 ...")
    send_tx(contract.functions.transferRecord(record_id, provider2.address), provider1)

    rec = contract.functions.getRecord(record_id).call()
    print("\nRecord after transfer:")
    print(f"   id          : {rec[0]}")
    print(f"   patientName : {rec[1]}")
    print(f"   dataHash    : {rec[2]}")
    print(f"   provider    : {rec[3]}  (should equal Provider 2)")
    print(f"   timestamp   : {rec[4]}")
    assert rec[3] == provider2.address, "Transfer did not update the holder!"
    print("\nInteraction complete. Record successfully added and transferred.")


if __name__ == "__main__":
    main()
