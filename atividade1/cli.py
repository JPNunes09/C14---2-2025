from __future__ import annotations
import argparse
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box
from .api import DeckAPI
from .blackjack import hand_value, is_blackjack, dealer_should_hit

console = Console()

def fmt_card(c: dict) -> str:
    return f"{c['value'].title()} of {c['suit'].title()}"

def show_hands(player, dealer, hide_dealer=False):
    table = Table.grid(expand=True)
    p_text = ", ".join(fmt_card(c) for c in player) + f"  [bold]({hand_value(player)})[/bold]"
    if hide_dealer:
        d_text = f"{fmt_card(dealer[0])}, [i]Hidden[/i]"
    else:
        d_text = ", ".join(fmt_card(c) for c in dealer) + f"  [bold]({hand_value(dealer)})[/bold]"
    table.add_row("[bold]Player[/bold]", p_text)
    table.add_row("[bold]Dealer[/bold]", d_text)
    console.print(Panel(table, box=box.ROUNDED))

def result_banner(text: str):
    console.rule(f"[bold]{text}")

def main():
    parser = argparse.ArgumentParser(description="Blackjack via Deck of Cards API (fallback offline).")
    parser.add_argument("--offline", action="store_true", help="Força modo offline (sem usar a API).")
    args = parser.parse_args()

    deck = DeckAPI(offline=args.offline)
    deck.shuffle()

    # mãos iniciais
    player = deck.draw(2)
    dealer = deck.draw(2)

    console.rule("[bold]Blackjack – Atividade 1")
    show_hands(player, dealer, hide_dealer=True)

    # checa blackjack natural
    if is_blackjack(player) and is_blackjack(dealer):
        show_hands(player, dealer, hide_dealer=False)
        result_banner("Empate: Blackjack dos dois!")
        return
    elif is_blackjack(player):
        show_hands(player, dealer, hide_dealer=False)
        result_banner("Você venceu com Blackjack!")
        return
    elif is_blackjack(dealer):
        show_hands(player, dealer, hide_dealer=False)
        result_banner("Dealer tem Blackjack. Você perdeu.")
        return

    # turno do jogador
    while True:
        val = hand_value(player)
        if val > 21:
            show_hands(player, dealer, hide_dealer=False)
            result_banner("Estourou! Você perdeu.")
            return
        choice = console.input("[bold cyan]Hit (h) ou Stand (s)? [/]").strip().lower()
        if choice in ("h","hit"):
            player += deck.draw(1)
            show_hands(player, dealer, hide_dealer=True)
        elif choice in ("s","stand"):
            break

    # turno do dealer
    while dealer_should_hit(dealer):
        dealer += deck.draw(1)

    # resultado final
    show_hands(player, dealer, hide_dealer=False)

    p, d = hand_value(player), hand_value(dealer)
    if d > 21:
        result_banner("Dealer estourou. Você venceu!")
    elif p > d:
        result_banner("Você venceu!")
    elif p < d:
        result_banner("Você perdeu.")
    else:
        result_banner("Empate.")

if __name__ == "__main__":
    main()