#!/usr/bin/env python3
"""
Database initialization script for Trading Scout MVP

This script creates all necessary database tables and indexes.
"""

import sqlite3
import os
from pathlib import Path


def init_database(db_path: str = "data/db/trading_scout.db") -> None:
    """
    Initialize the SQLite database with all required tables.

    Args:
        db_path: Path to the database file
    """
    # Ensure directory exists
    db_dir = os.path.dirname(db_path)
    if db_dir:
        Path(db_dir).mkdir(parents=True, exist_ok=True)

    # Connect to database
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Create twitter_mentions table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS twitter_mentions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            token_symbol TEXT NOT NULL,
            tweet_id TEXT NOT NULL,
            author TEXT,
            text TEXT,
            timestamp DATETIME NOT NULL,
            mentions_window TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(tweet_id)
        )
    """)

    # Create token_stats table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS token_stats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            token_symbol TEXT NOT NULL UNIQUE,
            mention_count_1m INTEGER DEFAULT 0,
            mention_count_5m INTEGER DEFAULT 0,
            mention_count_1h INTEGER DEFAULT 0,
            mention_count_24h INTEGER DEFAULT 0,
            baseline_rate REAL DEFAULT 0.0,
            current_rate REAL DEFAULT 0.0,
            velocity REAL DEFAULT 0.0,
            trend_score REAL DEFAULT 0.0,
            trend_level TEXT DEFAULT 'low',
            last_update DATETIME NOT NULL,
            updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Create paper_trades table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS paper_trades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            token_symbol TEXT NOT NULL,
            entry_price REAL NOT NULL,
            exit_price REAL,
            entry_time DATETIME NOT NULL,
            exit_time DATETIME,
            position_size REAL NOT NULL,
            pnl REAL,
            pnl_percentage REAL,
            status TEXT NOT NULL DEFAULT 'open',
            entry_trend_score REAL,
            exit_reason TEXT,
            notes TEXT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Create portfolio_history table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS portfolio_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME NOT NULL,
            total_value REAL NOT NULL,
            cash_balance REAL NOT NULL,
            positions_value REAL NOT NULL,
            open_positions_count INTEGER DEFAULT 0,
            unrealized_pnl REAL DEFAULT 0.0,
            realized_pnl REAL DEFAULT 0.0,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Create x402_payments table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS x402_payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_hash TEXT NOT NULL UNIQUE,
            amount REAL NOT NULL,
            currency TEXT NOT NULL,
            credits INTEGER NOT NULL,
            credit_pack_type TEXT,
            status TEXT DEFAULT 'pending',
            timestamp DATETIME NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Create x402_credits table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS x402_credits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            endpoint_id TEXT NOT NULL UNIQUE,
            endpoint_name TEXT NOT NULL,
            balance INTEGER DEFAULT 0,
            total_credits_purchased INTEGER DEFAULT 0,
            total_credits_used INTEGER DEFAULT 0,
            last_updated DATETIME NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Create user_preferences table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_preferences (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL UNIQUE,
            username TEXT,
            enable_trend_alerts BOOLEAN DEFAULT 1,
            enable_trade_alerts BOOLEAN DEFAULT 1,
            enable_summary_alerts BOOLEAN DEFAULT 1,
            min_trend_score_threshold INTEGER DEFAULT 70,
            quiet_hours_enabled BOOLEAN DEFAULT 0,
            quiet_hours_start TEXT DEFAULT '22:00',
            quiet_hours_end TEXT DEFAULT '08:00',
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Create alerts_log table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            alert_type TEXT NOT NULL,
            user_id INTEGER,
            token_symbol TEXT,
            message TEXT,
            status TEXT DEFAULT 'sent',
            sent_at DATETIME,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Create indexes for better query performance
    indexes = [
        "CREATE INDEX IF NOT EXISTS idx_twitter_mentions_token ON twitter_mentions(token_symbol)",
        "CREATE INDEX IF NOT EXISTS idx_twitter_mentions_timestamp ON twitter_mentions(timestamp)",
        "CREATE INDEX IF NOT EXISTS idx_token_stats_symbol ON token_stats(token_symbol)",
        "CREATE INDEX IF NOT EXISTS idx_token_stats_trend_score ON token_stats(trend_score)",
        "CREATE INDEX IF NOT EXISTS idx_paper_trades_token ON paper_trades(token_symbol)",
        "CREATE INDEX IF NOT EXISTS idx_paper_trades_status ON paper_trades(status)",
        "CREATE INDEX IF NOT EXISTS idx_paper_trades_entry_time ON paper_trades(entry_time)",
        "CREATE INDEX IF NOT EXISTS idx_portfolio_history_timestamp ON portfolio_history(timestamp)",
        "CREATE INDEX IF NOT EXISTS idx_x402_payments_timestamp ON x402_payments(timestamp)",
        "CREATE INDEX IF NOT EXISTS idx_alerts_log_type ON alerts_log(alert_type)",
    ]

    for index_sql in indexes:
        cursor.execute(index_sql)

    # Commit changes and close connection
    conn.commit()
    conn.close()

    print(f"✅ Database initialized successfully at: {db_path}")
    print("✅ All tables and indexes created")


def reset_database(db_path: str = "data/db/trading_scout.db") -> None:
    """
    Reset the database by dropping all tables and recreating them.

    WARNING: This will delete all data!

    Args:
        db_path: Path to the database file
    """
    if not os.path.exists(db_path):
        print(f"⚠️  Database does not exist at: {db_path}")
        return

    confirm = input("⚠️  This will delete all data. Are you sure? (yes/no): ")
    if confirm.lower() != 'yes':
        print("❌ Aborted")
        return

    os.remove(db_path)
    init_database(db_path)
    print("✅ Database reset complete")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Initialize Trading Scout MVP database")
    parser.add_argument(
        "--reset",
        action="store_true",
        help="Reset database (WARNING: deletes all data)"
    )
    parser.add_argument(
        "--db-path",
        default="data/db/trading_scout.db",
        help="Path to the database file"
    )

    args = parser.parse_args()

    if args.reset:
        reset_database(args.db_path)
    else:
        init_database(args.db_path)
