# RPS.py

import random

def player(prev_play, opponent_history=[]):
    """
    This function determines the next move for a Rock, Paper, Scissors game.
    It analyzes the opponent's history to predict their next move and counter it.
    """
    if not prev_play:
        opponent_history.clear()
        return random.choice(['R', 'P', 'S'])

    opponent_history.append(prev_play)

    if len(opponent_history) < 5:
        return random.choice(['R', 'P', 'S'])

    prediction = None
    
    # Analyze patterns of different lengths
    for length in range(4, 0, -1):
        last_sequence = tuple(opponent_history[-length:])
        
        model = {}
        for i in range(len(opponent_history) - length):
            pattern = tuple(opponent_history[i:i + length])
            next_move = opponent_history[i + length]
            
            if pattern not in model:
                model[pattern] = {}
            
            model[pattern][next_move] = model[pattern].get(next_move, 0) + 1
            
        if last_sequence in model:
            potential_next_moves = model[last_sequence]
            prediction = max(potential_next_moves, key=potential_next_moves.get)
            break

    if prediction is None:
        prediction = random.choice(['R', 'P', 'S'])

    winning_moves = {'R': 'P', 'P': 'S', 'S': 'R'}
    my_move = winning_moves[prediction]
    
    return my_move
