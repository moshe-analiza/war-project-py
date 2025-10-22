from utils.deck import compare_cards, create_deck, shuffle


def create_player(name="AI") -> dict:
    return {
        "name": name,
        "hand": [],
        "won_pile": []
    }


def init_game() -> dict:
    p1 = create_player("p1")
    p2 = create_player()
    deck = shuffle(create_deck())
    p1["hand"] = deck[:26]
    p2["hand"] = deck[26:]
    return {
        "deck": deck,
        "player_1": p1,
        "player_2": p2
    }

def play_round(p1: dict, p2: dict):
    p1_card = p1["hand"].pop()
    p2_card = p2["hand"].pop()
    result = compare_cards(p1_card, p2_card)
    if(result == "p1"):
        p1["won_pile"].append(p1_card)
        p1["won_pile"].append(p2_card)
    elif(result == "p2"):
        p2["won_pile"].append(p1_card)
        p2["won_pile"].append(p2_card)
    else:
        print("WAR")