# Trading Scout MVP 🚀

A comprehensive trading bot that scans Twitter for token mentions, detects trending tokens, and simulates paper trades to prove effectiveness. Built with Python 3.11+, integrates Telegram notifications and x402-layer protocol for API monetization.

## 🌟 Features

- **Twitter Token Scanning**: Real-time monitoring of Twitter for token mentions using bird CLI
- **Trend Detection**: Statistical analysis to identify trending tokens with spike detection
- **Paper Trading**: Simulated trading engine to test strategies without real money
- **Telegram Notifications**: Real-time alerts for trends and trades with interactive buttons
- **x402 Integration**: Monetize API endpoints via x402-layer protocol payments
- **Performance Tracking**: Comprehensive metrics and analytics
- **Web Dashboard**: Real-time monitoring and visualization

## 🏗️ Architecture

```
trading-scout-mvp/
├── src/
│   ├── scanners/          # Twitter scanner implementation
│   ├── analysis/          # Trend detection algorithms
│   ├── trading/           # Paper trading engine
│   ├── notifications/     # Telegram bot
│   ├── integrations/      # x402-layer integration
│   ├── utils/             # Configuration and utilities
│   └── main.py            # Orchestration loop
├── scripts/               # Utility scripts
├── config/                # Configuration files
├── data/
│   ├── db/               # SQLite database
│   └── logs/             # Application logs
├── docs/                 # Documentation
├── tests/                # Unit and integration tests
├── dashboard.py          # Web dashboard
├── pyproject.toml        # Python project config
├── requirements.txt      # Python dependencies
├── .env.example         # Environment variables template
└── README.md            # This file
```

## 📊 Tech Stack

- **Language**: Python 3.11+
- **Database**: SQLite
- **Twitter Integration**: bird CLI
- **Notifications**: python-telegram-bot
- **Web Framework**: FastAPI (dashboard)
- **Logging**: loguru
- **Scheduling**: APScheduler
- **Data Analysis**: pandas, numpy
- **Blockchain**: web3.py (x402 integration)

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or higher
- bird CLI installed and configured
- Telegram bot token (obtain from @BotFather)
- (Optional) x402 wallet credentials

### Installation

1. **Clone the repository**
   ```bash
   cd /Users/stephen/clawd/trading-scout-mvp
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   # or
   pip install -e .
   ```

3. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your actual values
   ```

4. **Initialize database**
   ```bash
   python scripts/init_db.py
   ```

5. **Start the bot**
   ```bash
   python src/main.py
   ```

6. **(Optional) Start the dashboard**
   ```bash
   python dashboard.py
   ```

## 📱 Telegram Commands

| Command | Description |
|---------|-------------|
| `/start` | Initialize the bot |
| `/status` | Get current system status |
| `/portfolio` | View paper trading portfolio |
| `/trends` | Show current trending tokens |
| `/trades` | View recent trades |
| `/help` | Show all commands |

## 🔧 Configuration

Key configuration parameters (see `config/settings.yaml`):

- **Trading**: `INITIAL_BALANCE`, `MAX_POSITION_SIZE`, `TAKE_PROFIT`, `STOP_LOSS`
- **Trend Detection**: `MIN_MENTIONS`, `TREND_MULTIPLIER`, `VELOCITY_THRESHOLD`
- **Scanning**: `SCAN_INTERVAL`, `TWITTER_SEARCH_QUERIES`, `MENTION_WINDOW`
- **Notifications**: `ENABLE_ALERTS`, `QUIET_HOURS`, `SUMMARY_INTERVAL`

## 📈 Trading Strategy

1. **Detection**: Monitor Twitter for token mentions
2. **Analysis**: Calculate trend score based on mention velocity
3. **Entry**: Open position when trend score exceeds threshold (HIGH trend)
4. **Exit**: Close position on:
   - Take profit reached (10% gain)
   - Stop loss triggered (5% loss)
   - Trend drops below threshold
   - Maximum hold time exceeded (4 hours)

## 🔒 x402-Layer Integration

The system supports monetization through x402-layer protocol:

- **Free Tier**: 100 Twitter searches per day
- **Paid Tier**: Unlimited searches via x402 credit purchase
- **API Monetization**: Sell trend signals as paid x402 API endpoint

## 📊 Dashboard

Access the web dashboard at `http://localhost:8000`:

- **/status**: System health and statistics
- **/portfolio**: Paper trading performance
- **/trends**: Current trending tokens
- **/trades**: Trade history and P&L

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_trend_detector.py
```

## 📚 Documentation

- `INSTALLATION.md` - Detailed setup instructions
- `CONFIGURATION.md` - All configuration options
- `API_REFERENCE.md` - x402 API documentation
- `TROUBLESHOOTING.md` - Common issues and solutions

## ⚠️ Disclaimer

**THIS IS SIMULATION ONLY. NOT FINANCIAL ADVICE.**

Trading Scout MVP is a paper trading simulation for educational purposes. Past performance does not guarantee future results. Always do your own research and consult with financial advisors before making real investments.

## 📄 License

MIT License - See LICENSE file for details

## 🤝 Contributing

Contributions welcome! Please read our contributing guidelines before submitting PRs.

## 📞 Support

For issues and questions:
- Create an issue on GitHub
- Check `TROUBLESHOOTING.md`
- Join our Telegram community

---

**Built by the Trading Scout Team** 💎
