from __future__ import annotations

def card_points(value: str) -> int:
    if value in ("JACK","QUEEN","KING"):
        return 10
    if value == "ACE":
        return 11
    try:
        return int(value)
    except ValueError:
        return 0

def hand_value(cards: list[dict]) -> int:
    total = sum(card_points(c["value"]) for c in cards)
    aces = sum(1 for c in cards if c["value"] == "ACE")
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
    return total

def is_blackjack(cards: list[dict]) -> bool:
    return len(cards) == 2 and hand_value(cards) == 21

def dealer_should_hit(dealer_cards: list[dict]) -> bool:
    return hand_value(dealer_cards) < 17