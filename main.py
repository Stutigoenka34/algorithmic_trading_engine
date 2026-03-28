# main.py
from bot import get_client
from wrapper import place_order
from placement_logic import validate_inputs
from validation import setup_logging
from cli import app
def main():
    logger = setup_logging()
    logger.info("Starting Trading Bot CLI...")
    app() # run Typer CLI
if __name__ == "__main__":
    main()
    