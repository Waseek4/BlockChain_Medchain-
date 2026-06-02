# Deployment & Submission Guide (Start-to-Finish)

This is your click-by-click checklist to deploy the contract, capture the
distinction-level evidence, run the code, and assemble the final submission.
Allow ~60–90 minutes the first time. **Do this well before the deadline
(2nd June 2026, 12:00 noon).**

---

## Part 1 — Set up MetaMask + free Sepolia test ETH (you have nothing yet)

1. **Install MetaMask.** Go to https://metamask.io → install the browser
   extension → "Create a new wallet" → save your Secret Recovery Phrase
   somewhere safe. (Use a brand-new, test-only wallet — never a wallet holding
   real funds.)
2. **Create a SECOND account** for the transfer demo: in MetaMask click the
   account icon → "Add account" → name it "Provider 2". You now have two
   addresses.
3. **Switch to the Sepolia test network.** Click the network dropdown (top
   left) → enable "Show test networks" in Settings if needed → select
   **Sepolia**.
4. **Get free test ETH** for Account 1 (and a little for Account 2): use a
   Sepolia faucet such as https://sepoliafaucet.com or
   https://www.alchemy.com/faucets/ethereum-sepolia (you may need a free
   Alchemy account). Paste your address, request ETH, wait ~30s. You only need
   a small amount (e.g. 0.05 Sepolia ETH).

---

## Part 2 — Compile & deploy the contract via Remix

1. Open **https://remix.ethereum.org**.
2. In the File Explorer, create a new file `PatientRecordContract.sol` and
   paste the contents of your `PatientRecordContract.sol`.
3. **Compile:** go to the "Solidity Compiler" tab → set compiler to **0.8.20**
   (or any 0.8.x ≥ 0.8.20) → click **Compile PatientRecordContract.sol**.
   Confirm a green tick. (Note the exact compiler version for Table 3.)
4. **Deploy:** go to the "Deploy & Run Transactions" tab → set **Environment**
   to **"Injected Provider - MetaMask"** → MetaMask pops up, connect Account 1
   → ensure the network shows **Sepolia** → click **Deploy** → confirm the
   transaction in MetaMask.
5. When confirmed, the contract appears under **"Deployed Contracts"**. Click
   the copy icon to copy the **contract address**.

### Capture deployment evidence (for Table 3 + screenshots)
- **Screenshot 1:** the Remix "Deployed Contracts" panel showing the address.
- Open **https://sepolia.etherscan.io**, paste the contract address, open the
  contract page. **Screenshot 2:** the contract overview + the deployment
  transaction. Record the **contract address, deployment tx hash, deployer
  address, block number, and gas used** into Table 3 of the report.

---

## Part 3 — Interact via Remix (quick visual evidence)

Still in Remix's "Deployed Contracts" panel, expand your contract:
1. `authorizeProvider` → paste **Account 2's address** → transact (confirm in
   MetaMask). This authorises Provider 2 to receive a record.
2. `addRecord` → enter e.g. `"Patient-Alpha"`, `"QmExampleHash123"` → transact.
3. Click `totalRecords` → should read `1`.
4. `transferRecord` → enter `1`, then **Account 2's address** → transact.
5. `getRecord` → enter `1` → confirm the `provider` field is now Account 2.
- **Screenshot 3:** Remix showing `totalRecords = 1` and the `getRecord`
  output after transfer. Copy the **tx hashes** of `addRecord` and
  `transferRecord` from the Remix terminal / Etherscan into Table 4.

---

## Part 4 — Interact via Python (the brief's required Python client)

This produces the strongest evidence and satisfies "create a Python script to
interact with the deployed contract".

1. **Get an RPC URL.** Create a free account at https://infura.io or
   https://alchemy.com → create an app on the **Sepolia** network → copy the
   HTTPS endpoint (looks like `https://sepolia.infura.io/v3/<KEY>`).
2. **Export your ABI from Remix:** Solidity Compiler tab → scroll to
   "Compilation Details" or click the ABI copy button → paste it into a new
   file `abi.json` next to `interact.py`.
3. **Create a `.env` file** (same folder as `interact.py`):
   ```
   SEPOLIA_RPC_URL=https://sepolia.infura.io/v3/YOUR_KEY
   PRIVATE_KEY=0xYOUR_ACCOUNT_1_PRIVATE_KEY
   SECOND_PRIVATE_KEY=0xYOUR_ACCOUNT_2_PRIVATE_KEY
   CONTRACT_ADDRESS=0xYOUR_DEPLOYED_CONTRACT_ADDRESS
   ```
   To export a private key in MetaMask: account menu → Account details →
   "Show private key". **Use test-only keys; never share or commit them.**
4. **Install dependencies and run:**
   ```bash
   pip install web3 python-dotenv
   python interact.py
   ```
5. The script prints tx hashes, block numbers and the record holder after
   transfer. **Screenshot 4:** the terminal output. Copy the tx hashes into
   Table 4.

> Tip: if you already did the add/transfer in Remix, `interact.py` will add a
> *second* record (id 2) — that's fine and gives you independent Python
> evidence. Both Remix and Python evidence together is ideal.

---

## Part 5 — Run the tests (evidence for Section 8)

**Python blockchain tests:**
```bash
python -m unittest test_blockchain -v
```
Expect `Ran 15 tests ... OK`. Screenshot the summary.

**Smart contract tests (Hardhat):**
```bash
npm init -y
npm install --save-dev hardhat chai @nomicfoundation/hardhat-toolbox
npx hardhat init        # choose "Create an empty hardhat.config.js"
# put PatientRecordContract.sol in ./contracts/
# put PatientRecordContract.test.js in ./test/
npx hardhat test
```
Expect all tests passing. Screenshot the summary.

> If you prefer not to install Hardhat, you can instead demonstrate the same
> test cases manually in Remix and screenshot each revert — but Hardhat is
> cleaner and stronger evidence.

You can also run the blockchain demo directly: `python blockchain.py`.

---

## Part 6 — Assemble and submit

The brief requires **three submissions**:

1. **A single PDF report** containing the report **and a copy of the code**:
   - Open `Report.md` in Microsoft Word (File → Open → select the .md), or
     paste it into a Word document.
   - Fill in every placeholder: name, ID, word count, Table 3 (deployment),
     Table 4 (interaction), and paste the 4 screenshots into Sections 6–8.
   - Paste the final code into **Appendix A**.
   - Insert Figure 1 — open `diagram_blockchain.mermaid` at
     https://mermaid.live, export a PNG, and place it in Section 4.6.
   - Export to PDF (File → Save As → PDF) and upload to **Turnitin/Moodle**.
2. **Python code separately:** `blockchain.py` (and `test_blockchain.py`,
   `interact.py`). A `.py` or `.ipynb` is accepted.
3. **Solidity code separately:** `PatientRecordContract.sol`.

### Pre-submission checklist (maps to the rubric)
- [ ] Name, ID, word count on cover page; anonymity respected (no name in body
      if your school marks anonymously — check Moodle).
- [ ] Deployment evidence: contract address **and** tx hashes present
      (top of the deployment marks).
- [ ] Both test tables filled with real Pass/Fail results + screenshots.
- [ ] Edge cases **and** vulnerabilities covered (already in the suites).
- [ ] Harvard references checked against the YSJ guide; add any extra sources
      you read.
- [ ] Figure 1 (chain diagram) and all tables render correctly in the PDF.
- [ ] Turnitin similarity reasonable — write reflective sections in your own
      words; this draft is a scaffold to learn from, not to copy verbatim.
- [ ] All three items uploaded before 12:00 noon, 2nd June 2026.

---

## Academic integrity note

This material is a learning scaffold: working code, a structured report draft
and the deployment know-how. To submit it as your own work you must understand
it, run it yourself, insert your genuine deployment evidence, and write the
discussion/reflection sections in your own voice. Cite any source you draw on.
Your submission goes through Turnitin, so verbatim reuse is risky and against
academic conduct policy.
