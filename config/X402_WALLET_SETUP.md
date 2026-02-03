# x402-Layer Wallet Setup Guide

This directory contains configuration for x402-layer protocol integration.

## What is x402-Layer?

x402 is a protocol for monetizing APIs via payment authentication. It allows you to:
- Require payment before accessing API endpoints
- Sell your trading signals as a service
- Manage credit-based access control

## Wallet Setup

### 1. Generate a New Wallet (if you don't have one)

You can generate a wallet using multiple methods:

#### Option A: Using MetaMask / Web3 Wallet
1. Install MetaMask browser extension
2. Create a new wallet
3. Switch to Base network (x402 supports Base)
4. Export private key (Settings -> Security & Privacy -> Reveal Private Key)
5. Copy the private key to your `.env` file

#### Option B: Using Python web3.py
```bash
python scripts/generate_wallet.py
```
This will generate a new wallet and save credentials securely.

#### Option C: Using x402 CLI (if available)
```bash
x402 wallet create
```

### 2. Add .env Configuration

Add the following to your `.env` file:

```bash
X402_ENABLED=true
X402_NETWORK=base
X402_CURRENCY=usdc
X402_WALLET_PRIVATE_KEY=your_private_key_here
```

⚠️ **IMPORTANT**: Never commit your private key to version control!

### 3. Fund Your Wallet

1. Get some ETH on Base network (for gas fees)
2. You can bridge from Ethereum mainnet or use a faucet
3. For testing: Base Goerli testnet faucet

### 4. Purchase Credits

The system will automatically purchase credit packs when needed:
- Credit Pack Price: $10 USD
- Credits per Pack: 1000
- Cost per API call: 1 credit

Credits are used for:
- Twitter API searches (free tier: 100/day)
- Trading signal API access (paid tier only)

## Security Best Practices

1. **Never share your private key**
2. **Use environment variables, never hardcode keys**
3. **Use a dedicated wallet for x402 (not your main wallet)**
4. **Enable 2FA on any exchange where you purchase crypto**
5. **Keep .env in .gitignore**
6. **Rotate keys if compromised**

## Network Configuration

### Supported Networks
- `base` (production)
- `base-goerli` (testnet)

### Supported Currencies
- `usdc` (USD Coin)
- `eth` (Ethereum)

## Testing with Testnet

For development/testing:
1. Use Base Goerli testnet
2. Get testnet ETH from faucet
3. Set `X402_NETWORK=base-goerli`
4. Test all functionality without real money

## Troubleshooting

### Issue: "Insufficient funds for gas"
- Solution: Ensure your wallet has ETH for gas fees on the selected network

### Issue: "Invalid private key format"
- Solution: Private key should be 64 hex characters (0x prefix optional)

### Issue: "Transaction failed"
- Solution: Check network connection, gas prices, and wallet balance

## Support

For x402-specific issues:
- Check x402-layer skill documentation at `/opt/homebrew/lib/node_modules/openclaw/skills/x402-layer/SKILL.md`
- Review x402 protocol documentation
- Contact x402 support channels

---

**Remember**: This is for API monetization. Paper trading simulation works without x402 integration.
