# Wallet integration (testnet)
MetaMask/Rabby/Trust: add network from `add-network.json`
(chainId 777001 / 0xbdb29, symbol ORAH 18dp, local RPC first;
public RPC URL replaces localhost at public testnet).
Test: import a DEVNET-ONLY account, get test coins, send 1 ORAH,
confirm in explorer. Never import a mainnet/real seed into devnet tools,
never paste mainnet seed into a website. Mainnet network params do not
exist yet and must differ (registered chain ID) at launch.
