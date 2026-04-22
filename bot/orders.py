from .client import client
import logging

def place_order(symbol, side, order_type, quantity, price=None):
    try:
        logging.info(f"Order request: {symbol}, {side}, {order_type}, {quantity}, {price}")

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )
        else:
            raise ValueError("Invalid order type")

        logging.info(f"Order response: {order}")

        return order

    except Exception as e:
        logging.error(f"Error: {str(e)}")
        return {"error": str(e)}