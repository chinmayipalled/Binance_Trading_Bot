import os
import click
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from bot.orders import place_order

# Load environment variables from .env
load_dotenv()

console = Console()

@click.group()
def cli():
    """Binance Futures Testnet Trading Bot"""
    pass

@cli.command()
@click.option('--symbol', required=True, prompt='Symbol (e.g., BTCUSDT)', help='Trading pair symbol.')
@click.option('--side', required=True, prompt='Side (BUY/SELL)', type=click.Choice(['BUY', 'SELL'], case_sensitive=False), help='Order side.')
@click.option('--type', 'order_type', required=True, prompt='Order Type (MARKET/LIMIT/STOP)', type=click.Choice(['MARKET', 'LIMIT', 'STOP'], case_sensitive=False), help='Order type.')
@click.option('--quantity', required=True, prompt='Quantity', type=float, help='Order quantity.')
@click.option('--price', type=float, help='Required for LIMIT or STOP orders.')
@click.option('--stop-price', type=float, help='Required for STOP orders.')
def place(symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None):
    """Place an order directly from the terminal."""
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        console.print("[bold red]API credentials not found! Please set BINANCE_API_KEY and BINANCE_API_SECRET in your .env file.[/bold red]")
        return
        
    try:
        # We manually handle interactive prompts for missing required fields depending on order type
        if order_type.upper() in ["LIMIT", "STOP"] and price is None:
            price = click.prompt('Price for this order', type=float)
            
        if order_type.upper() in ["STOP"] and stop_price is None:
            stop_price = click.prompt('Stop Price for this order', type=float)

        console.print("[yellow]Submitting order to Binance Futures Testnet...[/yellow]")
        
        response = place_order(
            api_key=api_key,
            api_secret=api_secret,
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
            stop_price=stop_price
        )
        
        # Display success summary
        summary = (
            f"[bold]Order ID:[/bold] {response.get('orderId')}\n"
            f"[bold]Status:[/bold] {response.get('status')}\n"
            f"[bold]Symbol:[/bold] {response.get('symbol')}\n"
            f"[bold]Side:[/bold] {response.get('side')}\n"
            f"[bold]Type:[/bold] {response.get('type')}\n"
            f"[bold]Executed Qty:[/bold] {response.get('executedQty')}\n"
            f"[bold]Avg Price:[/bold] {response.get('avgPrice')}"
        )
        console.print(Panel.fit(summary, title="[green]Order Success[/green]", border_style="green"))

    except ValueError as e:
        console.print(f"[bold red]Input Error:[/bold red] {e}")
    except RuntimeError as e:
        console.print(f"[bold red]API Error:[/bold red] {e}")
    except Exception as e:
        console.print(f"[bold red]Unexpected Error:[/bold red] {e}")

if __name__ == '__main__':
    cli()
