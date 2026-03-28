import typer
from bot import get_client
from wrapper import place_order
from placement_logic import validate_inputs
from validation import setup_logging
app = typer.Typer()
@app.command()
def status():
    """Check Binance client connectively"""
    client = get_client()
    try:
        ping = client.ping()
        typer.echo("✅ Binance connection OK")
    except Exception as e:
        typer.echo(f"❌ Connection failed: {e}")
def trade(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    """
    Place an order on Binance Futures Testnet.
    """

    try:
        validate_inputs(symbol, side.upper(), order_type.upper(), quantity, price)
        result = place_order(symbol, side.upper(), order_type.upper(), quantity, price)
        if result:
            typer.echo("✅ Trade executed successfully.")
        else:
            typer.echo("❌ Trade execution failed.")
    except Exception as e:
        typer.echo(f"X Validation/Execution error: {e}")
