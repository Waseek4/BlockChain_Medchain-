// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract PatientRecordContract {
    uint256 public totalRecords;
    address public immutable owner;

    struct Record {
        uint256 id;
        string patientName;
        string dataHash;
        address provider;
        uint256 timestamp;
        bool exists;
    }

    mapping(uint256 => Record) public records;
    mapping(address => bool) public authorizedProviders;

    event ProviderAuthorized(address indexed provider);
    event ProviderRevoked(address indexed provider);
    event RecordAdded(uint256 indexed id, address indexed provider, string dataHash);
    event RecordTransferred(uint256 indexed id, address indexed from, address indexed to);

    error NotOwner();
    error NotAuthorized();
    error RecordDoesNotExist(uint256 id);
    error NotRecordHolder();
    error TargetNotAuthorized(address provider);
    error ZeroAddress();
    error EmptyData();

    modifier onlyOwner() {
        if (msg.sender != owner) revert NotOwner();
        _;
    }

    modifier onlyAuthorized() {
        if (!authorizedProviders[msg.sender]) revert NotAuthorized();
        _;
    }

    constructor() {
        owner = msg.sender;
        authorizedProviders[msg.sender] = true;
        emit ProviderAuthorized(msg.sender);
    }

    function authorizeProvider(address provider) external onlyOwner {
        if (provider == address(0)) revert ZeroAddress();
        authorizedProviders[provider] = true;
        emit ProviderAuthorized(provider);
    }

    function revokeProvider(address provider) external onlyOwner {
        authorizedProviders[provider] = false;
        emit ProviderRevoked(provider);
    }

    function addRecord(string calldata patientName, string calldata dataHash)
        external
        onlyAuthorized
        returns (uint256 id)
    {
        if (bytes(dataHash).length == 0) revert EmptyData();

        totalRecords += 1;
        id = totalRecords;

        records[id] = Record({
            id: id,
            patientName: patientName,
            dataHash: dataHash,
            provider: msg.sender,
            timestamp: block.timestamp,
            exists: true
        });

        emit RecordAdded(id, msg.sender, dataHash);
    }

    function transferRecord(uint256 id, address to) external onlyAuthorized {
        Record storage rec = records[id];

        if (!rec.exists) revert RecordDoesNotExist(id);
        if (rec.provider != msg.sender) revert NotRecordHolder();
        if (to == address(0)) revert ZeroAddress();
        if (!authorizedProviders[to]) revert TargetNotAuthorized(to);

        address from = rec.provider;
        rec.provider = to;

        emit RecordTransferred(id, from, to);
    }

    function getRecord(uint256 id)
        external
        view
        returns (
            uint256 recordId,
            string memory patientName,
            string memory dataHash,
            address provider,
            uint256 timestamp
        )
    {
        Record storage rec = records[id];
        if (!rec.exists) revert RecordDoesNotExist(id);
        return (rec.id, rec.patientName, rec.dataHash, rec.provider, rec.timestamp);
    }

    function isAuthorized(address provider) external view returns (bool) {
        return authorizedProviders[provider];
    }
}
