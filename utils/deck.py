import random
OPTION_SUITS = ["H", "C", "D", "S"]


def create_card(rank: str, suite: str) -> dict:
    rank = rank.upper()
    suite = suite.upper()
    dict_ranks = {
        "2": 2,
        "3": 3,
        "4": 4,
        "5": 5,
        "6": 6,
        "7": 7,
        "8": 8,
        "9": 9,
        "10": 10,
        "J": 11,
        "Q": 12,
        "K": 13,
        "A": 14,
    }
    if (rank not in dict_ranks or
            suite not in OPTION_SUITS):
        return None
    return {
        "rank": rank,
        "suite": suite,
        "value": dict_ranks[rank]
    }


def compare_cards(p1_card: dict, p2_card: dict) -> str:
    if (p1_card["value"] > p2_card["value"]):
        return "p1"
    elif (p1_card["value"] < p2_card["value"]):
        return "p2"
    return "WAR"


def create_deck() -> list[dict]:
    result = []
    for i in range(2, 11):
        tmp_dict = create_card(str(i), OPTION_SUITS[0])
        result.append(tmp_dict)
    for i in range(2, 11):
        tmp_dict = create_card(str(i), OPTION_SUITS[1])
        result.append(tmp_dict)
    for i in range(2, 11):
        tmp_dict = create_card(str(i), OPTION_SUITS[2])
        result.append(tmp_dict)
    for i in range(2, 11):
        tmp_dict = create_card(str(i), OPTION_SUITS[3])
        result.append(tmp_dict)
    speical_ranks = ["J","Q", "K","A"]
    for rank in speical_ranks:
        for j in range(4):
            tmp_dict = create_card(rank, OPTION_SUITS[j])
            result.append(tmp_dict)       
    return result


def shuffle(deck: list[dict]) -> list[dict]:
    tmp_deck = deck[:]
    for i in range(1000):
        while(True):
            index1 = random.randrange(0,len(tmp_deck))
            index2 = random.randrange(0,len(tmp_deck))
            if(index1 != index2):
                break
        tmp_card = tmp_deck[index1]
        tmp_deck[index1] = tmp_deck[index2]
        tmp_deck[index2] = tmp_card
    return tmp_deck