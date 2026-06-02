<div align="center">

# 🏥⛓️ MedChain — Blockchain for Patient Record Management

**A Proof-of-Work blockchain and a live Ethereum smart contract that make patient records tamper-evident, auditable, and privacy-preserving.**

Built for **LDS7006M Blockchain** · Level 7 · 20 Credits

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Solidity](https://img.shields.io/badge/Solidity-^0.8.20-363636?logo=solidity&logoColor=white)
![Network](https://img.shields.io/badge/Network-Sepolia%20Testnet-29b6f6)
![Tests](https://img.shields.io/badge/Tests-39%20passing-2ea44f)
![Status](https://img.shields.io/badge/Deployed-Verified%20on%20Etherscan-6f42c1)

</div>

---

## 📖 Overview

Patient records are scattered across hospitals, clinics and labs, hard to reconcile, and a prime target for tampering. **MedChain** is a proof-of-concept that shows how blockchain can give healthcare providers a single, tamper-evident and auditable view of records — without ever exposing sensitive clinical data on a public ledger.

The project is built for the fictional client **HealthCare Innovations Ltd.** and delivers two complementary artefacts:

1. **A Proof-of-Work blockchain in Python**, written from first principles, that demonstrates *how* a distributed ledger achieves integrity — block structure, genesis, mining and longest-chain consensus.
2. **A Solidity smart contract (`PatientRecordContract`)**, deployed live to the Ethereum **Sepolia** testnet, that automates the real workflow: adding a patient record and transferring it between *authorised* providers, with a full on-chain audit trail.

> 🔐 **Design principle:** no clinical data ever touches the chain. Only a cryptographic hash pointing to an encrypted, off-chain record is stored — keeping the system compatible with data-protection law (UK GDPR / DPA 2018).

---

## ✨ Key Features

| | Feature | Description |
|---|---|---|
| 🧱 | **Block structure** | `index`, `previous_hash`, `timestamp`, `data`, `nonce`, `hash` |
| ⛏️ | **Proof-of-Work** | Adjustable difficulty; tunable security/performance trade-off |
| 🔗 | **Longest-chain consensus** | Adopts the longest *valid* chain; rejects fraudulent forks |
| 🛡️ | **Tamper detection** | Any edit breaks the hash chain and is caught instantly |
| 👩‍⚕️ | **Provider whitelist** | Only authorised clinicians can add or transfer records |
| 🔁 | **Record transfer** | Records move only between authorised providers |
| 🧾 | **Event audit trail** | Every action emits an immutable, indexed event |
| 🚫 | **Custom errors** | Gas-efficient, descriptive reverts for every failure mode |
| 🐍 | **Python client** | `web3.py` script to drive the live contract end-to-end |

---

## 🏗️ Architecture

```
                 ┌──────────────────────────────────────────┐
   Provider 1    │            Ethereum (Sepolia)            │
  ┌───────────┐  │   ┌────────────────────────────────┐     │
  │  MetaMask │──┼──▶│     PatientRecordContract        │     │
  └───────────┘  │   │  • totalRecords                  │     │
                 │   │  • records[ ]   (hash pointers)  │     │
   Provider 2    │   │  • authorizedProviders[ ]        │     │
  ┌───────────┐  │   │  • addRecord / transferRecord    │     │
  │  MetaMask │◀─┼───│  • events: RecordAdded/Transferred│    │
  └───────────┘  │   └────────────────┬─────────────────┘     │
                 └────────────────────┼──────────────────────┘
                                      │ stores only a hash of
                                      ▼
                       ┌──────────────────────────────┐
                       │  Off-chain encrypted store     │
                       │  (e.g. IPFS / database)        │
                       │  holds the real medical record │
                       └──────────────────────────────┘
```

---

## 📡 Live Deployment (Sepolia Testnet)

| Item | Value |
|------|-------|
| **Contract address** | [`0x8f5d0b475992b0118cd18c2296ff7602f78360fe`](https://sepolia.etherscan.io/address/0x8f5d0b475992b0118cd18c2296ff7602f78360fe) |
| **Network** | Sepolia (chain ID `11155111`) |
| **Deployment tx** | `0x5691501859e8a5d0da55e24ba3aa65e903a72bc0e8eb5d2e4df7c47e3c79340d` |
| **Deployer / owner** | `0x9b20f2fD439E0fCE0512D5c66a1D48A19Ac3a986` |
| **Gas used** | 1,306,789 |

✅ Verified live — every transaction (deploy, authorise, add, transfer) is publicly viewable on Etherscan.

---

## 📂 Repository Structure

```
.
├── blockchain.py                  # Proof-of-Work blockchain (core artefact)
├── test_blockchain.py             # 20 unit tests (unittest)
├── PatientRecordContract.sol      # The smart contract
├── interact.py                    # web3.py client for the live contract
├── abi.json                       # Contract ABI for the client
├── PatientRecordContract.test.js  # 19 Hardhat/Chai contract tests
├── hardhat-tests/                 # Hardhat project to run the contract tests
├── Charts/                        # Generated analytics (gas, mining, etc.)
├── Screenshots/                   # Deployment & interaction evidence
├── Report.docx                    # Full assessment report
└── README.md                      # You are here
```

---

## 🚀 Quick Start

### 1️⃣ Python blockchain

```bash
python blockchain.py              # run the mining + consensus demo
python -m unittest test_blockchain -v   # run the 20 unit tests
```

### 2️⃣ Smart-contract tests (Hardhat)

```bash
cd hardhat-tests
npm install
npx hardhat test                  # 19 tests, all passing
```

### 3️⃣ Talk to the live contract (web3.py)

```bash
pip install web3 python-dotenv
# create a .env file (see below), then:
python interact.py
```

---

## 🔑 Configuration

Create a **`.env`** file in the project root. ⚠️ This file is git-ignored and must **never** be committed — it holds private keys.

```env
SEPOLIA_RPC_URL=https://eth-sepolia.g.alchemy.com/v2/YOUR_KEY
PRIVATE_KEY=0xYOUR_ACCOUNT_1_PRIVATE_KEY
SECOND_PRIVATE_KEY=0xYOUR_ACCOUNT_2_PRIVATE_KEY
CONTRACT_ADDRESS=0x8f5d0b475992b0118cd18c2296ff7602f78360fe
```

---

## 🧪 Testing at a Glance

| Suite | Framework | Tests | Coverage |
|-------|-----------|:-----:|----------|
| Blockchain | `unittest` | 20 | genesis, PoW, linking, tamper detection, consensus |
| Smart contract | Hardhat + Chai | 19 | access control, add/transfer, edge cases, reverts |
| **Total** | | **39 ✅** | normal · boundary · adversarial |

Testing deliberately covers not just the *happy path* but boundary inputs (empty data, zero address, non-existent records) and adversarial scenarios (unauthorised callers, fraudulent longer chains, forged blocks).

---

## 🧠 How It Works (in 30 seconds)

- **Integrity:** each block stores the hash of the one before it. Change any byte of history and every later hash breaks — tampering is *detectable*, not just discouraged.
- **Proof-of-Work:** to add a block you must brute-force a `nonce` until the hash starts with N zeros. Hard to produce, trivial to verify — that asymmetry is what secures the chain.
- **Consensus:** when nodes disagree, the longest *valid* chain wins; an invalid chain is rejected no matter how long.
- **Smart contract:** the same trust guarantees, now enforced automatically — only whitelisted providers act, and every action is logged on-chain forever.

---

## ⚖️ Privacy, Law & Ethics

Blockchain immutability collides with the **GDPR right to erasure**. MedChain resolves this by storing only a hash on-chain: delete the off-chain encrypted record and the on-chain pointer becomes meaningless. The report discusses this trade-off, plus the social and ethical questions (equitable access, energy use of PoW, entrenchment of errors) that any real healthcare deployment must answer.

---

## ⚠️ Disclaimer

This is an **academic proof of concept** on a test network using valueless test ether. It is **not** production software and must not be used with real patient data without audited access control, real encrypted off-chain storage, a permissioned consensus mechanism, and a professional security audit.

---

<div align="center">

*Built as a Creative Artefact for LDS7006M Blockchain — demonstrating cryptographic integrity, smart-contract security, and responsible design for healthcare.*

</div>
