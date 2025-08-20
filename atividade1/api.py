from __future__ import annotations
from typing import List, Dict, Optional
import random
import requests

DECK_API = "https://deckofcardsapi.com/api/deck"

class DeckAPI:
    """Wrapper simples para a Deck of Cards API, com fallback offline."""
    def __init__(self, offline: bool = False):
        self.offline = offline
        self.deck_id: Optional[str] = None
        self._local_deck: Optional[list[dict]] = None

    # ---------- Modo API ----------
    def _api_new_deck(self) -> None:
        r = requests.get(f"{DECK_API}/new/shuffle/", params={"deck_count": 1}, timeout=8)
        r.raise_for_status()
        self.deck_id = r.json()["deck_id"]

    def _api_draw(self, count: int) -> list[dict]:
        assert self.deck_id
        r = requests.get(f"{DECK_API}/{self.deck_id}/draw/", params={"count": count}, timeout=8)
        r.raise_for_status()
        return r.json()["cards"]

    # ---------- Modo local ----------
    def _local_build_deck(self) -> None:
        values = ["ACE","2","3","4","5","6","7","8","9","10","JACK","QUEEN","KING"]
        suits = ["HEARTS","DIAMONDS","CLUBS","SPADES"]
        deck = []
        for s in suits:
            for v in values:
                # Gera um "code" simbólico
                short = {"ACE":"A","JACK":"J","QUEEN":"Q","KING":"K"}.get(v, v)
                code = f"{short}{s[0]}"
                deck.append({"value": v, "suit": s, "code": code})
        random.shuffle(deck)
        self._local_deck = deck

    def _local_draw(self, count: int) -> list[dict]:
        assert self._local_deck is not None
        drawn, self._local_deck = self._local_deck[:count], self._local_deck[count:]
        return drawn

    # ---------- Público ----------
    def shuffle(self) -> None:
        if self.offline:
            self._local_build_deck()
            return
        try:
            self._api_new_deck()
        except Exception:
            self.offline = True
            self._local_build_deck()

    def draw(self, count: int) -> list[dict]:
        if self.offline:
            return self._local_draw(count)
        try:
            return self._api_draw(count)
        except Exception:
            # fallback tardio
            self.offline = True
            if self._local_deck is None:
                self._local_build_deck()
            return self._local_draw(count)