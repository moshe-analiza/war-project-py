if (__name__ == "__main__"):
    from game_logic.game import init_game, play_round
    points_player_1 = 0
    points_player_2 = 0
    control_game = init_game()
    while (len(control_game["player_1"]["hand"]) > 0 and len(control_game["player_1"]["hand"]) > 0):
        play_round(control_game["player_1"], control_game["player_2"])
    for card in control_game["player_1"]["won_pile"]:
        points_player_1 += card["value"]
    for card in control_game["player_2"]["won_pile"]:
        points_player_2 += card["value"]
    if (points_player_1 > points_player_2):
        print("p1 WIN")
    elif (points_player_1 < points_player_2):
        print("p2 WIN")
    else:
        print("EQUAL")