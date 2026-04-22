# Binance Futures Trading Bot (Testnet)

## Features
- Place MARKET and LIMIT orders
- Supports BUY and SELL
- CLI-based input using argparse
- Logging of requests and responses
- Error handling and validation

## Setup

1. Clone the repo
2. Install dependencies:
   pip install -r requirements.txt

3. Create `.env` file:
   API_KEY=your_api_key
   API_SECRET=your_api_secret

4. Run examples:

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

## Notes
- Uses Binance Futures Testnet
- Ensure API keys are valid