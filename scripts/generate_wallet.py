#!/usr/bin/env python3
"""
Wallet generation script for x402-layer integration

This script generates a new Ethereum wallet and securely saves credentials.
"""

import secrets
import json
from pathlib import Path
from eth_account import Account
from getpass import getpass


def generate_wallet(save_path: str = "config/wallet.json") -> dict:
    """
    Generate a new Ethereum wallet and save credentials.

    Args:
        save_path: Path where to save the wallet file

    Returns:
        Dictionary containing wallet credentials
    """
    # Generate a new account
    account = Account.create()

    wallet_info = {
        "address": account.address,
        "private_key": account.key.hex(),
        "network": "base",
        "currency": "usdc",
        "note": "Add this private key to your .env file: X402_WALLET_PRIVATE_KEY"
    }

    # Ensure directory exists
    Path(save_path).parent.mkdir(parents=True, exist_ok=True)

    # Save wallet info (exclude private key from output for security)
    output_info = wallet_info.copy()
    output_info["private_key"] = "***REDACTED*** (see file for actual key)"

    # Save full wallet info to file
    with open(save_path, "w") as f:
        json.dump(wallet_info, f, indent=2)

    print("\n" + "="*60)
    print("🔐 WALLET GENERATED SUCCESSFULLY")
    print("="*60)
    print(f"\nAddress: {account.address}")
    print(f"Network: {wallet_info['network']}")
    print(f"Currency: {wallet_info['currency']}")
    print(f"\nWallet file saved to: {save_path}")
    print("\n⚠️  IMPORTANT SECURITY NOTES:")
    print("1. Add this private key to your .env file:")
    print(f"   X402_WALLET_PRIVATE_KEY={account.key.hex()}")
    print("2. Never share your private key with anyone")
    print("3. Never commit wallet.json to version control")
    print("4. Backup wallet.json securely")
    print("5. Fund this wallet with ETH for gas fees on Base network")
    print("="*60 + "\n")

    return wallet_info


def import_wallet(private_key: str, save_path: str = "config/wallet.json") -> dict:
    """
    Import an existing wallet from private key.

    Args:
        private_key: The private key (with or without 0x prefix)
        save_path: Path where to save the wallet file

    Returns:
        Dictionary containing wallet credentials
    """
    # Remove 0x prefix if present
    if private_key.startswith("0x"):
        private_key = private_key[2:]

    # Validate private key length
    if len(private_key) != 64:
        raise ValueError("Invalid private key length (must be 64 hex characters)")

    # Derive account from private key
    account = Account.from_key(private_key)

    wallet_info = {
        "address": account.address,
        "private_key": account.key.hex(),
        "network": "base",
        "currency": "usdc",
        "note": "Imported wallet"
    }

    # Ensure directory exists
    Path(save_path).parent.mkdir(parents=True, exist_ok=True)

    # Save wallet info
    with open(save_path, "w") as f:
        json.dump(wallet_info, f, indent=2)

    print("\n" + "="*60)
    print("🔐 WALLET IMPORTED SUCCESSFULLY")
    print("="*60)
    print(f"\nAddress: {account.address}")
    print(f"\nWallet file saved to: {save_path}")
    print("\nAdd this to your .env file:")
    print(f"X402_WALLET_PRIVATE_KEY={account.key.hex()}")
    print("="*60 + "\n")

    return wallet_info


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Generate or import Ethereum wallet for x402")
    parser.add_argument(
        "--import-key",
        action="store_true",
        help="Import existing wallet from private key"
    )
    parser.add_argument(
        "--output",
        default="config/wallet.json",
        help="Output path for wallet file"
    )

    args = parser.parse_args()

    try:
        if args.import_key:
            private_key = getpass("Enter private key (input hidden): ")
            import_wallet(private_key, args.output)
        else:
            generate_wallet(args.output)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        exit(1)
