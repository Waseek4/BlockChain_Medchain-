const { expect } = require("chai");
const { ethers } = require("hardhat");

describe("PatientRecordContract", function () {
  let contract, owner, provider2, attacker;

  beforeEach(async function () {
    [owner, provider2, attacker] = await ethers.getSigners();
    const Factory = await ethers.getContractFactory("PatientRecordContract");
    contract = await Factory.deploy();
    await contract.waitForDeployment();
  });

  describe("Deployment", function () {
    it("sets the deployer as owner", async function () {
      expect(await contract.owner()).to.equal(owner.address);
    });

    it("auto-authorises the owner as a provider", async function () {
      expect(await contract.isAuthorized(owner.address)).to.equal(true);
    });

    it("starts with totalRecords = 0", async function () {
      expect(await contract.totalRecords()).to.equal(0n);
    });
  });

  describe("Provider management", function () {
    it("owner can authorise a new provider", async function () {
      await expect(contract.authorizeProvider(provider2.address))
        .to.emit(contract, "ProviderAuthorized")
        .withArgs(provider2.address);
      expect(await contract.isAuthorized(provider2.address)).to.equal(true);
    });

    it("non-owner cannot authorise a provider", async function () {
      await expect(
        contract.connect(attacker).authorizeProvider(attacker.address)
      ).to.be.revertedWithCustomError(contract, "NotOwner");
    });

    it("reverts when authorising the zero address", async function () {
      await expect(
        contract.authorizeProvider(ethers.ZeroAddress)
      ).to.be.revertedWithCustomError(contract, "ZeroAddress");
    });

    it("owner can revoke a provider", async function () {
      await contract.authorizeProvider(provider2.address);
      await contract.revokeProvider(provider2.address);
      expect(await contract.isAuthorized(provider2.address)).to.equal(false);
    });
  });

  describe("addRecord", function () {
    it("authorised provider can add a record and totalRecords increments", async function () {
      await expect(contract.addRecord("Patient-A", "QmHashA"))
        .to.emit(contract, "RecordAdded")
        .withArgs(1, owner.address, "QmHashA");
      expect(await contract.totalRecords()).to.equal(1n);
    });

    it("stores the record fields correctly", async function () {
      await contract.addRecord("Patient-A", "QmHashA");
      const rec = await contract.getRecord(1);
      expect(rec[0]).to.equal(1n);
      expect(rec[1]).to.equal("Patient-A");
      expect(rec[2]).to.equal("QmHashA");
      expect(rec[3]).to.equal(owner.address);
    });

    it("unauthorised caller cannot add a record", async function () {
      await expect(
        contract.connect(attacker).addRecord("X", "QmHashX")
      ).to.be.revertedWithCustomError(contract, "NotAuthorized");
    });

    it("reverts on empty dataHash", async function () {
      await expect(
        contract.addRecord("Patient-A", "")
      ).to.be.revertedWithCustomError(contract, "EmptyData");
    });

    it("assigns sequential ids across multiple records", async function () {
      await contract.addRecord("A", "h1");
      await contract.addRecord("B", "h2");
      await contract.addRecord("C", "h3");
      expect(await contract.totalRecords()).to.equal(3n);
      expect((await contract.getRecord(3))[1]).to.equal("C");
    });
  });

  describe("transferRecord", function () {
    beforeEach(async function () {
      await contract.authorizeProvider(provider2.address);
      await contract.addRecord("Patient-A", "QmHashA");
    });

    it("current holder can transfer to another authorised provider", async function () {
      await expect(contract.transferRecord(1, provider2.address))
        .to.emit(contract, "RecordTransferred")
        .withArgs(1, owner.address, provider2.address);
      const rec = await contract.getRecord(1);
      expect(rec[3]).to.equal(provider2.address);
    });

    it("reverts when transferring a non-existent record", async function () {
      await expect(
        contract.transferRecord(999, provider2.address)
      ).to.be.revertedWithCustomError(contract, "RecordDoesNotExist");
    });

    it("reverts when caller is not the record holder", async function () {
      await expect(
        contract.connect(provider2).transferRecord(1, provider2.address)
      ).to.be.revertedWithCustomError(contract, "NotRecordHolder");
    });

    it("reverts when recipient is not authorised", async function () {
      await expect(
        contract.transferRecord(1, attacker.address)
      ).to.be.revertedWithCustomError(contract, "TargetNotAuthorized");
    });

    it("reverts when unauthorised account attempts a transfer", async function () {
      await expect(
        contract.connect(attacker).transferRecord(1, provider2.address)
      ).to.be.revertedWithCustomError(contract, "NotAuthorized");
    });

    it("reverts when transferring to the zero address", async function () {
      await expect(
        contract.transferRecord(1, ethers.ZeroAddress)
      ).to.be.revertedWithCustomError(contract, "ZeroAddress");
    });
  });

  describe("getRecord", function () {
    it("reverts for a record that does not exist", async function () {
      await expect(
        contract.getRecord(1)
      ).to.be.revertedWithCustomError(contract, "RecordDoesNotExist");
    });
  });
});
