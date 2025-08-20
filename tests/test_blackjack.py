from atividade1.blackjack import hand_value

def test_hand_value_simple():
    hand = [{"value":"10","suit":"HEARTS"},{"value":"KING","suit":"SPADES"}]
    assert hand_value(hand) == 20

def test_hand_value_ace_adjust():
    hand = [{"value":"ACE","suit":"HEARTS"},{"value":"KING","suit":"SPADES"},{"value":"2","suit":"CLUBS"}]
    assert hand_value(hand) == 13

def test_hand_value_multi_aces():
    hand = [{"value":"ACE","suit":"HEARTS"},{"value":"ACE","suit":"SPADES"},{"value":"9","suit":"DIAMONDS"}]
    assert hand_value(hand) == 21