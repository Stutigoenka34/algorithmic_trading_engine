from bot import get_client
from validation import logger
def place_order(symbol, side, order_type, quantity, price=None):
    client = get_client() #initialize only when needed
    try:
        logger.info(f"Placing order: {symbol} {side} {order_type} qty={quantity} price={price}")
        if order_type == "MARKET":
            order = place_order.futures_create_order(
                symbol=symbol, side=side, type="MARKET", quantity=quantity
            )
        elif order_type == "LIMIT":
            if price is None:
                raise ValueError("Price required for LIMIT order")
            order = place_order.futures_create_order(
                symbol=symbol, side=side, type="LIMIT",
                quantity=quantity, price=price, timeInForce="GTC"
                )
        else:
            raise ValueError("Invalid order type")
        print("=== Order Request Summary ===")
        print(f"Symbol: {symbol}, Side: {side}, Type: {order_type}, Qty: {quantity}, Price: {price}")
        print("=== Order Response ===")
        print(f"OrderId: {order.get('orderId')}, Status: {order.get('status')}, ExecutedQty: {order.get('executedQty')}, AvgPrice: {order.get('avgPrice')}")
        print("✅ Order placed successfully")
        logger.info(f"Order response: {order}")
        return order
    except Exception as e:
        print("X Order failed:", e)
        logger.error(f"Error placing order: {e}")
        return None
                