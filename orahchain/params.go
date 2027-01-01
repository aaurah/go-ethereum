// Package orahchain holds OrahChain testnet candidate parameters.
// Testnet only: no mainnet, no coin sale. Minimal-diff patch on top of
// pinned go-ethereum v1.17.12; no consensus/EVM changes.
package orahchain

const (
	ChainID        = 777001 // candidate, unregistered — register before public use
	NetworkID      = 777001
	CoinName       = "OrahChain"
	CoinSymbol     = "ORAH"
	CoinDecimals   = 18
	MaxSupplyORAH  = 21_000_000
	FounderORAH    = 6_300_000
	FounderWallets = 88
	CliquePeriod   = 2 // seconds, testnet v1
	CliqueEpoch    = 30000
	Signers        = 7
	GasLimit       = 30_000_000
	UpstreamTag    = "v1.17.12"
)
