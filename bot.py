import sys
from binance import Client
from config import api_key, secret_key
from logger import setup_logger

logger = setup_logger()

client = Client(api_key, secret_key, testnet=True)

def validate_inputs(symbol, side, order_type, quantity, price=None):
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")
    if float(quantity) <= 0:
        raise ValueError("Quantity must be greater than 0")
    if order_type == "LIMIT" and price is None:
        raise ValueError("Limit order requires price")

def place_order(symbol, side, order_type, quantity, price=None):
    try:
        validate_inputs(symbol, side, order_type, quantity, price)

        if order_type == "MARKET":
            order = client.create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
        else:
            order = client.create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce="GTC",
                quantity=quantity,
                price=price
            )

        logger.info(f"Order placed: {order}")
        print("Order successful")
        print(order)

    except Exception as e:
        logger.error(str(e))
        print("Error:", e)

if __name__ == "__main__":
    # Usage:
    # python bot.py BTCUSDT BUY MARKET 0.001
    # python bot.py BTCUSDT SELL LIMIT 0.001 95000

    args = sys.argv[1:]

    if len(args) < 4:
        print("Usage: python bot.py SYMBOL SIDE TYPE QTY [PRICE]")
        sys.exit(1)

    symbol = args[0]
    side = args[1]
    order_type = args[2]
    quantity = args[3]
    price = args[4] if len(args) == 5 else None

    place_order(symbol, side, order_type, quantity, price)
