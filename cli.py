import bot.logging_config
import argparse
from bot.orders import place_order

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    print("\n📌 Order Request:")
    print(vars(args))

    if args.type == "LIMIT" and not args.price:
        print("❌ Price required for LIMIT orders")
        return

    response = place_order(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    print("\n📊 Order Response:")
    print(response)

if __name__ == "__main__":
    main()