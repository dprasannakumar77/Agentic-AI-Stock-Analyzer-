import os
import pandas as pd
import yfinance as yf
import talib
import webbrowser
import math
from fyers_apiv3 import fyersModel
from fuzzywuzzy import fuzz, process
import json
from typing import Dict, List, Optional
import datetime
import csv

# Fyers API credentials (replace with yours)
FYERS_CLIENT_ID = "your-fyers-client-id"
FYERS_APP_SECRET = "your-fyers-app-secret"
FYERS_REDIRECT_URI = "your-redirect-uri"  # e.g., http://localhost

class AgenticTradingAgent:
    def __init__(self):
        self.fyers = None
        self.instruments = None
        self.authenticate_fyers()
        self.load_instruments()
    
    def authenticate_fyers(self):
        """Authenticate with Fyers API"""
        session = fyersModel.SessionModel(
            client_id=FYERS_CLIENT_ID,
            secret_key=FYERS_APP_SECRET,
            redirect_uri=FYERS_REDIRECT_URI,
            response_type="code",
            grant_type="authorization_code"
        )
        generateTokenUrl = session.generate_authcode()
        print("🔐 Login URL:", generateTokenUrl)
        webbrowser.open(generateTokenUrl)
        auth_code = input("📝 Enter auth_code from redirect URL: ")
        
        session.set_token(auth_code)
        response = session.generate_token()
        access_token = response['access_token']
        
        self.fyers = fyersModel.FyersModel(
            client_id=FYERS_CLIENT_ID,
            token=access_token,
            is_async=False,
            log_path=""
        )
        print("✅ Fyers authenticated successfully!")
    
    def load_instruments(self):
        """Load NSE instruments for symbol resolution (expanded static map; extend with API if needed)"""
        self.instruments = {
            "reliance": "RELIANCE",
            "tcs": "TCS",
            "hdfcbank": "HDFCBANK",
            "infosys": "INFY",
            "icicibank": "ICICIBANK",
            "hindunilvr": "HINDUNILVR",
            "lt": "LT",
            "bhartiartl": "BHARTIARTL",
            "itc": "ITC",
            "sbin": "SBIN",
            "sunpharma": "SUNPHARMA",
            "axisbank": "AXISBANK",
            "kotakbank": "KOTAKBANK",
            "maruti": "MARUTI",
            "nestleind": "NESTLEIND",
            # Add more NSE stocks as needed
        }
        print("📊 Instruments loaded for symbol resolution")
    
    def resolve_stock_symbol(self, stock_input: str) -> Optional[str]:
        """Convert stock name to NSE symbol"""
        stock_input = stock_input.lower().strip()
        
        # Direct ticker check
        if stock_input.upper() in self.instruments.values():
            return stock_input.upper()
        
        # Check common stocks mapping
        if stock_input in self.instruments:
            return self.instruments[stock_input].upper()
        
        # Fuzzy matching
        all_names = list(self.instruments.keys()) + list(self.instruments.values())
        match = process.extractOne(stock_input, all_names, scorer=fuzz.ratio)
        
        if match and match[1] > 70:
            matched_symbol = self.instruments.get(match[0].lower(), match[0])
            print(f"🔍 Matched '{stock_input}' → {matched_symbol}")
            return matched_symbol.upper()
        
        # Fallback: Try direct NSE lookup via yfinance
        try:
            test_ticker = f"{stock_input.upper()}.NS"
            yf.download(test_ticker, period="1d", progress=False)
            print(f"✅ Resolved '{stock_input}' → {test_ticker}")
            return stock_input.upper()
        except:
            print(f"❌ Could not resolve symbol for '{stock_input}'")
            return None
    
    def fetch_market_data(self, ticker: str, period: str = "1y", timeframe: str = "1d") -> Dict:
        """Fetch and analyze market data for 20/200 EMA strategy"""
        symbol = f"NSE:{ticker}-EQ"
        yf_ticker = f"{ticker}.NS"
        
        # Historical data
        data = yf.download(yf_ticker, period=period, interval=timeframe, progress=False)
        if data.empty:
            raise ValueError(f"No data found for {ticker}")
        
        # Real-time quote
        quote_response = self.fyers.quotes({"symbols": symbol})
        if quote_response['s'] != 'ok':
            raise ValueError(f"Quote error: {quote_response.get('message', 'Unknown')}")
        
        quote = quote_response['d'][0]['v']
        close = float(quote['lp'])
        
        # Update latest bar
        latest_idx = data.index[-1]
        data.loc[latest_idx, 'Close'] = close
        if 'Volume' in data.columns:
            data.loc[latest_idx, 'Volume'] = quote.get('volume', data['Volume'].iloc[-1])
        
        # Indicators
        data['EMA20'] = talib.EMA(data['Close'], timeperiod=20)
        data['EMA200'] = talib.EMA(data['Close'], timeperiod=200)
        data['RSI'] = talib.RSI(data['Close'], timeperiod=14)
        
        # Signals
        latest = data.iloc[-1]
        prev = data.iloc[-2]
        is_bounce = (prev['Close'] <= prev['EMA20']) and (latest['Close'] > latest['EMA20'])
        recent_data = data.iloc[-10:]
        swing_low = recent_data['Low'].min()
        ema200_slope = (latest['EMA200'] - data.iloc[-5]['EMA200']) > 0
        
        return {
            "ticker": ticker,
            "close": float(latest['Close']),
            "ema20": float(latest['EMA20']),
            "ema200": float(latest['EMA200']),
            "rsi": float(latest['RSI']),
            "swing_low": float(swing_low),
            "is_bounce": is_bounce,
            "slope_ema200": ema200_slope,
            "data": data  # Full data for backtesting
        }
    
    def evaluate_strategy(self, data: Dict, max_position: float = 10000, portfolio_size: float = 200000) -> Dict:
        """20/200 EMA support strategy evaluation"""
        action = "hold"
        qty = 0
        stop_loss = 0.0
        target = 0.0
        reason = "No trade signal detected"
        
        close = data['close']
        ema20 = data['ema20']
        ema200 = data['ema200']
        rsi = data['rsi']
        swing_low = data['swing_low']
        is_bounce = data['is_bounce']
        slope_ema200 = data['slope_ema200']
        
        if (close > ema200 and slope_ema200 and is_bounce and rsi > 40):
            action = "buy"
            stop_loss = max(ema20 * 0.98, swing_low * 0.99)
            risk_per_share = close - stop_loss
            risk_per_trade = 0.01 * portfolio_size
            max_qty_by_risk = risk_per_trade / risk_per_share
            max_qty_by_position = max_position / close
            qty = math.floor(min(max_qty_by_risk, max_qty_by_position))
            target = close + 2 * risk_per_share
            reason = f"✅ BUY SIGNAL: Pullback to EMA20 bounce in uptrend. Close: ₹{close:.2f}, EMA20: ₹{ema20:.2f}, EMA200: ₹{ema200:.2f}, RSI: {rsi:.1f}, SL: ₹{stop_loss:.2f}, Target: ₹{target:.2f}"
        
        elif close < ema20 or close < ema200:
            action = "sell"
            reason = f"❌ SELL SIGNAL: Price broke EMA20 (₹{ema20:.2f}) or EMA200 (₹{ema200:.2f}). Close: ₹{close:.2f}"
        
        return {
            "action": action,
            "quantity": qty,
            "stop_loss": stop_loss,
            "target": target,
            "reason": reason,
            "metrics": {"close": close, "ema20": ema20, "ema200": ema200, "rsi": rsi}
        }
    
    def execute_trade(self, decision: Dict, ticker: str) -> str:
        """Execute trade via Fyers API"""
        action = decision['action']
        qty = decision['quantity']
        stop_loss = decision['stop_loss']
        
        if action == "hold" or qty == 0:
            return "No trade executed - HOLD signal"
        
        try:
            symbol = f"NSE:{ticker}-EQ"
            side = 1 if action == "buy" else -1
            order_type = 2  # Market
            
            if action == "sell":
                positions = self.fyers.get_positions()
                if positions['s'] == 'ok':
                    for pos in positions['data']:
                        if pos['symbol'] == symbol and int(pos['netQty']) > 0:
                            qty = int(pos['netQty'])
                            break
                    else:
                        return "No open position found to sell"
            
            order_data = {
                "symbol": symbol,
                "qty": qty,
                "type": order_type,
                "side": side,
                "productType": "INTRADAY",
                "limitPrice": 0,
                "stopPrice": 0,
                "validity": "DAY",
                "disclosedQty": 0,
                "offlineOrder": False,
                "stopLoss": stop_loss if action == "buy" and stop_loss > 0 else 0,
                "takeProfit": 0
            }
            
            response = self.fyers.place_order(order_data)
            if response['s'] == 'ok':
                order_id = response['data']['id']
                return f"✅ {action.upper()} ORDER EXECUTED\nSymbol: {ticker}\nQuantity: {qty}\nOrder ID: {order_id}\nStop Loss: ₹{stop_loss:.2f}" if stop_loss > 0 else ""
            else:
                return f"❌ Order failed: {response.get('message', 'Unknown error')}"
                
        except Exception as e:
            return f"❌ Execution error: {str(e)}"
    
    def backtest_strategy(self, ticker: str, period: str = "2y", timeframe: str = "1d"):
        """Backtest the 20/200 EMA strategy"""
        data = self.fetch_market_data(ticker, period, timeframe)['data']
        
        trades = []
        position = None
        for i in range(20, len(data)):  # Skip initial for EMA calc
            latest = data.iloc[i]
            prev = data.iloc[i-1]
            is_bounce = (prev['Close'] <= prev['EMA20']) and (latest['Close'] > latest['EMA20'])
            slope_ema200 = (latest['EMA200'] - data.iloc[i-5]['EMA200']) > 0
            swing_low = data['Low'].iloc[i-10:i].min()
            
            if (latest['Close'] > latest['EMA200'] and slope_ema200 and 
                is_bounce and latest['RSI'] > 40 and not position):
                sl = max(latest['EMA20'] * 0.98, swing_low * 0.99)
                risk_per_share = latest['Close'] - sl
                qty = math.floor(10000 / risk_per_share)  # Example sizing
                target = latest['Close'] + 2 * risk_per_share
                position = {"entry": latest['Close'], "sl": sl, "target": target, "qty": qty}
                trades.append({"date": latest.name, "action": "buy", "price": latest['Close'], "qty": qty})
            
            elif position and (latest['Close'] < latest['EMA20'] or latest['Close'] < latest['EMA200']):
                profit = (latest['Close'] - position['entry']) * position['qty']
                trades.append({"date": latest.name, "action": "sell", "price": latest['Close'], "qty": position['qty'], "profit": profit})
                position = None
        
        # Metrics
        if trades:
            profits = [t['profit'] for t in trades if 'profit' in t]
            win_rate = len([p for p in profits if p > 0]) / len(profits) if profits else 0
            total_profit = sum(profits)
            print(f"📊 Backtest Results for {ticker}:\nTrades: {len(trades)//2}\nWin Rate: {win_rate:.2%}\nTotal Profit: ₹{total_profit:.2f}")
        else:
            print("📊 No trades in backtest period")
        
        return trades
    
    def log_trade(self, ticker: str, decision: Dict, execution: str):
        """Log trade to CSV"""
        with open('trade_log.csv', 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([
                datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                ticker,
                decision['action'],
                decision['quantity'],
                decision['metrics']['close'],
                decision['stop_loss'],
                decision['target'],
                decision['reason'],
                execution
            ])
        print("📝 Trade logged to trade_log.csv")
    
    def analyze_stock(self, stock_input: str, max_position: float = 10000, portfolio_size: float = 200000, backtest_only: bool = False):
        """Main pipeline"""
        print(f"\n🔍 Analyzing {stock_input}...")
        
        ticker = self.resolve_stock_symbol(stock_input)
        if not ticker:
            return {"error": f"Could not resolve symbol for '{stock_input}'"}
        
        try:
            market_data = self.fetch_market_data(ticker)
            print(f"📊 Fetched data for {ticker}.NS")
            
            if backtest_only:
                return self.backtest_strategy(ticker)
            
            decision = self.evaluate_strategy(market_data, max_position, portfolio_size)
            print(decision['reason'])
            
            execution_result = self.execute_trade(decision, ticker)
            print(execution_result)
            
            self.log_trade(ticker, decision, execution_result)
            
            return {
                "ticker": ticker,
                "decision": decision,
                "execution": execution_result
            }
            
        except Exception as e:
            error_msg = f"Analysis failed for {ticker}: {str(e)}"
            print(f"❌ {error_msg}")
            return {"error": error_msg}
    
    def run_interactive(self):
        """Interactive mode"""
        print("🚀 Agentic AI Trading System - 20/200 EMA Strategy")
        print("Enter stock names (e.g., 'reliance', 'TCS') or 'quit' to exit")
        print("Type 'backtest <stock>' for backtesting")
        
        while True:
            user_input = input("\n📈 Enter command: ").strip()
            if user_input.lower() in ['quit', 'exit', 'q']:
                break
            
            if user_input.startswith('backtest '):
                stock_input = user_input.split(' ', 1)[1]
                self.analyze_stock(stock_input, backtest_only=True)
                continue
            
            stock_input = user_input
            max_position = float(input("💰 Max position (INR, default 10000): ") or 10000)
            portfolio_size = float(input("💼 Portfolio (INR, default 200000): ") or 200000)
            
            self.analyze_stock(stock_input, max_position, portfolio_size)

def main():
    agent = AgenticTradingAgent()
    agent.run_interactive()

if __name__ == "__main__":
    main()