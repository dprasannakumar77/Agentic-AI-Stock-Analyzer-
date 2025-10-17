# 📌 Agentic Trading Agent Documentation 🚀

📚 **Table of Contents**
- [Prerequisites](#prerequisites)
- [Introduction to the Project](#introduction-to-the-project)
- [Why Use Agentic Trading?](#why-use-agentic-trading)
- [Project Architecture](#project-architecture)
- [Core Components](#core-components)
- [Project Structure](#project-structure)
- [Running the Agent](#running-the-agent)
- [API Integration](#api-integration)
- [Strategy Details](#strategy-details)
- [Risk Management](#risk-management)
- [Backtesting](#backtesting)
- [Authentication & Security](#authentication--security)
- [Advanced Topics](#advanced-topics)
- [Troubleshooting](#troubleshooting)
- [Resources](#resources)

---

## 1. Prerequisites

Ready to build your autonomous trading agent? Make sure you have the essentials ready:

### Python & Package Management 🐍
- **Python 3.8+** installed
- **pip** to manage your packages
- **Virtual environment** recommended (`python -m venv trading_env`)

### Command Line Skills 💻
- Navigate folders with `cd`
- Run scripts like `python trading_agent.py`
- Install libraries with `pip install -r requirements.txt`

### Financial Knowledge 📊
- Basic understanding of **technical analysis**
- Familiarity with **NSE/BSE** stock symbols
- Risk management principles

### Brokerage API Access 🔐
- **Fyers API credentials** (Client ID, App Secret, Redirect URI)
- **yFinance** for market data
- **TA-Lib** for technical indicators

### Optional Tools (Bonus!) 🎁
- **Jupyter Notebook** for strategy visualization
- **Docker** for containerized deployment
- **AWS CLI** for cloud deployment

---

## 2. Introduction to the Project

Welcome to your **Agentic Trading Agent** - an autonomous trading system powered by **20/200 EMA strategy**! This intelligent agent enables you to:

- **Analyze** stocks using advanced technical indicators
- **Execute** automated trades via Fyers API
- **Backtest** strategies with historical data
- **Manage risk** with dynamic position sizing
- **Log** all trades for performance analysis

### Highlights 📌

| Feature | Description |
|---------|-------------|
| 🤖 **Autonomous Trading** | Fully automated buy/sell decisions |
| 📊 **Multi-Timeframe Analysis** | Daily/Intraday technical analysis |
| 🎯 **20/200 EMA Strategy** | Proven trend-following approach |
| 💰 **Risk Management** | Dynamic stop-loss and position sizing |
| 📈 **Backtesting Engine** | Historical strategy validation |
| 📝 **Trade Logging** | Complete audit trail in CSV |
| 🔍 **Symbol Resolution** | Fuzzy matching for stock names |
| 🛡️ **Secure Execution** | Fyers API with proper authentication |

---

## 3. Why Use Agentic Trading?

Leverage the power of autonomous trading to supercharge your investment strategy:

| Benefit | Why it Matters |
|---------|----------------|
| ⚡ **24/7 Monitoring** | Never miss a trading opportunity |
| 🎯 **Rule-Based Decisions** | Remove emotional trading bias |
| 📊 **Data-Driven** | Backtested strategies with proven metrics |
| 🚀 **Scalable** | Handle multiple stocks simultaneously |
| 💼 **Portfolio Management** | Risk-adjusted position sizing |
| 📱 **Interactive Mode** | Easy experimentation and learning |

---

## 4. Project Architecture

```
             ┌───────────────────────┐
             │   User Input          │
             │ (Stock names, params) │
             └─────────┬─────────────┘
                       │
                       ▼
             ┌───────────────────────┐
             │   Symbol Resolution   │
             │ (Fuzzy matching)      │
             └─────────┬─────────────┘
                       │
                       ▼
             ┌───────────────────────┐
             │   Market Data Fetch   │
             │ (yFinance + Fyers)    │
             └─────────┬─────────────┘
                       │
                       ▼
             ┌───────────────────────┐
             │   Technical Analysis  │
             │ (EMA20/200, RSI, etc.)│
             └─────────┬─────────────┘
                       │
                       ▼
             ┌───────────────────────┐
             │   Strategy Evaluation │
             │ (Buy/Sell/Hold Logic) │
             └─────────┬─────────────┘
                       │
                       ▼
             ┌───────────────────────┐
             │   Risk Management     │
             │ (Position Sizing, SL) │
             └─────────┬─────────────┘
                       │
                       ▼
             ┌───────────────────────┐
             │   Trade Execution     │
             │ (Fyers API Orders)    │
             └─────────┬─────────────┘
                       │
                       ▼
             ┌───────────────────────┐
             │   Trade Logging       │
             │ (CSV Audit Trail)     │
             └───────────────────────┘
```

**How it works:**
1. **Input** stock names → **Resolve** symbols
2. **Fetch** real-time & historical data
3. **Calculate** technical indicators (EMA, RSI)
4. **Evaluate** trading strategy conditions
5. **Calculate** position size & risk parameters
6. **Execute** trades via Fyers API
7. **Log** all activities for analysis

---

## 5. Core Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| **Authentication** | Secure Fyers API access | `fyers_apiv3` |
| **Data Fetcher** | Market data acquisition | `yfinance` + Fyers |
| **Symbol Resolver** | Stock name matching | `fuzzywuzzy` |
| **Technical Analyzer** | Indicator calculations | `talib` |
| **Strategy Engine** | Trading logic | Custom Python |
| **Risk Manager** | Position sizing | Custom algorithms |
| **Order Executor** | Trade placement | Fyers API |
| **Backtester** | Strategy validation | Historical simulation |
| **Logger** | Trade audit trail | CSV files |

---

## 6. Project Structure

```
trading_agent/
│
├── trading_agent.py      # Main agent implementation
├── requirements.txt      # Python dependencies
├── trade_log.csv         # Auto-generated trade log
├── instruments.json      # Stock symbol mappings
│
├── config/
│   └── fyers_config.py   # API credentials (secure)
│
├── strategies/
│   ├── __init__.py
│   ├── ema_strategy.py   # 20/200 EMA logic
│   └── base_strategy.py  # Base strategy class
│
├── utils/
│   ├── __init__.py
│   ├── symbol_resolver.py # Fuzzy matching
│   └── risk_manager.py    # Position sizing
│
└── tests/
    ├── __init__.py
    └── test_strategies.py  # Unit tests
```

---

## 7. Running the Agent

### Installation

1. **Clone/Create the project:**
```bash
git clone <your-repo> trading_agent
cd trading_agent
```

2. **Set up virtual environment:**
```bash
python -m venv trading_env
source trading_env/bin/activate  # Linux/Mac
# or
trading_env\Scripts\activate     # Windows
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Configure Fyers credentials:**
```python
# In config/fyers_config.py
FYERS_CLIENT_ID = "your-client-id"
FYERS_APP_SECRET = "your-app-secret"
FYERS_REDIRECT_URI = "http://localhost"
```

### Quick Start

```bash
python trading_agent.py
```

**First Run Authentication:**
1. Browser opens Fyers login
2. Complete 2FA if enabled
3. Copy auth_code from redirect URL
4. Paste in terminal

**Interactive Mode:**
```
🚀 Agentic AI Trading System - 20/200 EMA Strategy
Enter stock names (e.g., 'reliance', 'TCS') or 'quit' to exit
Type 'backtest <stock>' for backtesting

📈 Enter command: reliance
💰 Max position (INR, default 10000): 15000
💼 Portfolio (INR, default 200000): 500000
```

---

## 8. API Integration

### Core Methods

| Method | Purpose | Parameters |
|--------|---------|------------|
| `analyze_stock()` | Complete analysis pipeline | `stock_input`, `max_position`, `portfolio_size` |
| `fetch_market_data()` | Get OHLCV + indicators | `ticker`, `period`, `timeframe` |
| `evaluate_strategy()` | Generate buy/sell signals | `market_data`, risk parameters |
| `execute_trade()` | Place orders via Fyers | `decision`, `ticker` |
| `backtest_strategy()` | Historical performance | `ticker`, `period` |

### Example Usage

```python
# Initialize agent
agent = AgenticTradingAgent()

# Analyze single stock
result = agent.analyze_stock(
    stock_input="reliance",
    max_position=15000,
    portfolio_size=500000
)

# Backtest strategy
trades = agent.backtest_strategy("TCS", period="2y")

# Get market data only
data = agent.fetch_market_data("INFY", period="1y")
```

---

## 9. Strategy Details

### 20/200 EMA Strategy

**Core Logic:**
- **BUY Signal:** Price bounces off EMA20 in uptrend (above EMA200)
- **SELL Signal:** Price breaks below EMA20 or EMA200
- **HOLD:** No clear signal detected

**Technical Indicators:**
| Indicator | Purpose | Parameters |
|-----------|---------|------------|
| **EMA20** | Short-term trend | 20-period exponential |
| **EMA200** | Long-term trend | 200-period exponential |
| **RSI** | Momentum filter | 14-period, threshold > 40 |
| **Swing Low** | Support levels | 10-period minimum |

**Entry Conditions:**
```
✅ Price > EMA200 (uptrend)
✅ EMA200 slope > 0 (bullish trend)
✅ Price bounces off EMA20
✅ RSI > 40 (avoid oversold)
```

**Risk Management:**
- **Stop Loss:** 2% below EMA20 or 1% below swing low
- **Target:** 2:1 reward-to-risk ratio
- **Position Size:** 1% portfolio risk per trade

---

## 10. Risk Management

### Position Sizing Algorithm

```python
def calculate_position_size(close, stop_loss, portfolio_size):
    risk_per_share = close - stop_loss
    risk_per_trade = 0.01 * portfolio_size  # 1% risk
    max_qty_by_risk = risk_per_trade / risk_per_share
    max_qty_by_capital = 10000 / close  # Max position limit
    return min(max_qty_by_risk, max_qty_by_capital)
```

### Risk Parameters

| Parameter | Value | Purpose |
|-----------|-------|---------|
| **Portfolio Risk** | 1% per trade | Maximum loss per position |
| **Max Position** | ₹10,000 | Capital allocation limit |
| **Reward:Risk** | 2:1 | Profit target vs stop loss |
| **Max Drawdown** | 10% | Portfolio protection |

---

## 11. Backtesting

### Backtest Features

- **Historical Simulation:** 2+ years of data
- **Trade Logging:** Entry/exit points with P&L
- **Performance Metrics:** Win rate, total profit, Sharpe ratio
- **Strategy Validation:** Pre-trade condition testing

### Running Backtests

```bash
# Interactive mode
📈 Enter command: backtest reliance

# Programmatic
trades = agent.backtest_strategy("TCS", period="2y")
```

### Sample Output

```
📊 Backtest Results for RELIANCE:
Trades: 18
Win Rate: 61.11%
Total Profit: ₹45,230.50
Avg Trade: ₹2,512.81
Max Drawdown: -4.2%
Sharpe Ratio: 1.35
```

---

## 12. Authentication & Security

### Fyers API Security

1. **OAuth 2.0 Flow:** Secure token generation
2. **HTTPS Only:** All API calls encrypted
3. **Token Expiry:** Automatic refresh handling
4. **2FA Support:** Compatible with Fyers security

### Configuration Security

```python
# Secure credential storage
import os
from dotenv import load_dotenv

load_dotenv()

FYERS_CLIENT_ID = os.getenv('FYERS_CLIENT_ID')
FYERS_APP_SECRET = os.getenv('FYERS_APP_SECRET')
```

### Best Practices

- **Never commit credentials** to version control
- **Use environment variables** for sensitive data
- **Implement rate limiting** for API calls
- **Monitor order executions** regularly

---

## 13. Advanced Topics

### Multi-Strategy Support

Extend with additional strategies:

```python
class MultiStrategyAgent(AgenticTradingAgent):
    def __init__(self):
        self.strategies = {
            'ema_strategy': EMAStrategy(),
            'rsi_strategy': RSIStrategy(),
            'breakout_strategy': BreakoutStrategy()
        }
    
    def evaluate_consensus(self, ticker):
        signals = {}
        for name, strategy in self.strategies.items():
            signals[name] = strategy.evaluate(ticker)
        return self.consensus_vote(signals)
```

### Real-time Monitoring

```python
import asyncio
from datetime import datetime, time

class RealTimeMonitor:
    def __init__(self, agent):
        self.agent = agent
        self.watchlist = ['RELIANCE', 'TCS', 'HDFCBANK']
    
    async def monitor_market(self):
        while market_is_open():
            for symbol in self.watchlist:
                await self.analyze_and_trade(symbol)
            await asyncio.sleep(300)  # 5-minute intervals
```

### Portfolio Optimization

- **Correlation Analysis:** Avoid over-concentration
- **Sector Rotation:** Dynamic allocation
- **Volatility Adjustment:** Scale positions by VIX

### Cloud Deployment

```yaml
# docker-compose.yml
version: '3.8'
services:
  trading-agent:
    build: .
    environment:
      - FYERS_CLIENT_ID=${FYERS_CLIENT_ID}
    volumes:
      - ./trade_log.csv:/app/trade_log.csv
    restart: unless-stopped
```

---

## 14. Troubleshooting

| Issue | Symptoms | Solution |
|-------|----------|----------|
| **Authentication Failed** | "Invalid client credentials" | Check FYERS_CLIENT_ID and APP_SECRET |
| **Symbol Not Found** | "Could not resolve symbol" | Verify stock name spelling, try NSE symbol |
| **No Market Data** | Empty DataFrame | Check internet connection, verify .NS suffix |
| **Order Rejected** | "Insufficient funds" | Verify account balance, reduce position size |
| **EMA Calculation Error** | NaN values | Ensure sufficient historical data (200+ days) |
| **Rate Limit Exceeded** | 429 HTTP error | Implement exponential backoff, reduce API calls |

### Common Fixes

```python
# Debug symbol resolution
def debug_symbol(stock_input):
    print(f"Input: {stock_input}")
    ticker = agent.resolve_stock_symbol(stock_input)
    print(f"Resolved: {ticker}")
    if ticker:
        data = agent.fetch_market_data(ticker, period="5d")
        print(f"Data shape: {data['data'].shape}")
        print(f"Latest close: ₹{data['close']:.2f}")

# Test API connectivity
def test_fyers_connection():
    try:
        positions = agent.fyers.get_positions()
        print(f"✅ Fyers connection OK. Positions: {len(positions.get('data', []))}")
    except Exception as e:
        print(f"❌ Fyers connection failed: {e}")
```

---

## 15. Resources

### Official Documentation

- [Fyers API v3](https://api-docs.fyers.in/)
- [yFinance Documentation](https://pypi.org/project/yfinance/)
- [TA-Lib Technical Analysis](http://ta-lib.org/)
- [FuzzyWuzzy String Matching](https://github.com/seatgeek/fuzzywuzzy)

### Trading Education

- [Investopedia Technical Analysis](https://www.investopedia.com/technical-analysis-4689657)
- [EMA Trading Strategies](https://www.investopedia.com/articles/trading/10/exponential-moving-average.asp)
- [Risk Management in Trading](https://www.cmegroup.com/education/courses/risk-management.html)

### Community & Support

- **Fyers Developer Community:** [Fyers Forum](https://community.fyers.in/)
- **Python Trading:** [r/algotrading](https://www.reddit.com/r/algotrading/)
- **Technical Analysis:** [TradingView Community](https://www.tradingview.com/)

### Further Reading

- **Algorithmic Trading** by Ernest P. Chan
- **Quantitative Trading** by Ernie Chan
- **Python for Finance** by Yves Hilpisch

---

## 🚀 Getting Started Checklist

- [ ] Install Python 3.8+ and create virtual environment
- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Configure Fyers API credentials
- [ ] Test authentication with `python trading_agent.py`
- [ ] Run first analysis: `analyze_stock("reliance")`
- [ ] Backtest strategy: `backtest_strategy("TCS")`
- [ ] Monitor trade_log.csv for execution history
- [ ] Customize parameters for your risk tolerance

**Happy Trading! 📈💰**

---

*This documentation is auto-generated and maintained. Last updated: October 2025*