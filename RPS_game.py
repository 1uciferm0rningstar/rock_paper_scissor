# RPS_game.py

import random

def play(player1, player2, num_games, verbose=False):
    """
    Plays a series of Rock, Paper, Scissors games between two players.
    """
    p1_wins = 0
    p2_wins = 0
    p1_prev_play = ''
    p2_prev_play = ''

    # Reset player history by calling them with an empty string
    player1('')
    player2('')

    for _ in range(num_games):
        p1_play = player1(p2_prev_play)
        p2_play = player2(p1_prev_play)

        if p1_play == p2_play:
            winner = "Tie"
        elif (p1_play == "R" and p2_play == "S") or \
             (p1_play == "S" and p2_play == "P") or \
             (p1_play == "P" and p2_play == "R"):
            p1_wins += 1
            winner = "Player 1"
        else:
            p2_wins += 1
            winner = "Player 2"

        if verbose:
            print(f"Player 1: {p1_play}, Player 2: {p2_play}, Winner: {winner}")

        p1_prev_play = p1_play
        p2_prev_play = p2_play

    games_won_p1 = p1_wins
    games_won_p2 = p2_wins

    print("Final Results:")
    print(f"Player 1 wins: {games_won_p1}")
    print(f"Player 2 wins: {games_won_p2}")

    if num_games == 0:
        print("Win percentage: 0.00%")
        return

    win_percentage = (games_won_p1 / num_games) * 100
    print(f"Player 1 win percentage: {win_percentage:.2f}%")

    return

# --- Bot Definitions ---

def quincy(prev_play, opponent_history=[]):
    if not prev_play:
        opponent_history.clear()
    
    opponent_history.append(prev_play)
    choices = ["R", "P", "S", "S", "P"]
    return choices[len(opponent_history) % 5]

def mrugesh(prev_play, opponent_history=[]):
    if not prev_play:
        prev_play = 'R'
    opponent_history.append(prev_play)
    
    winning_moves = {'R': 'P', 'P': 'S', 'S': 'R'}
    return winning_moves[opponent_history[-1]]

def kris(prev_play, opponent_history=[]):
    if not prev_play:
        prev_play = 'R'
    opponent_history.append(prev_play)
    
    winning_moves = {'R': 'P', 'P': 'S', 'S': 'R'}
    return winning_moves[prev_play]

def abby(prev_play, opponent_history=[]):
    if not prev_play:
        opponent_history.clear()
        return "R"
        
    opponent_history.append(prev_play)
    
    if len(opponent_history) > 1:
        most_frequent = max(set(opponent_history), key=opponent_history.count)
    else:
        most_frequent = "R"
        
    winning_moves = {'R': 'P', 'P': 'S', 'S': 'R'}
    return winning_moves[most_frequent]
