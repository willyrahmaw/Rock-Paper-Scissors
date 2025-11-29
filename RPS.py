
import random

def player(prev_play, opponent_history=[]):

    if prev_play != "":
        opponent_history.append(prev_play)

    def counter_move(move):
        if move == "R": return "P"
        if move == "P": return "S"
        if move == "S": return "R"
        return random.choice(["R","P","S"])

    if len(opponent_history) < 2:
        return random.choice(["R","P","S"])

    pair_dict = {}

    for i in range(len(opponent_history) - 2):
        pair = (opponent_history[i], opponent_history[i+1])
        nxt = opponent_history[i+2]
        if pair not in pair_dict:
            pair_dict[pair] = {"R":0, "P":0, "S":0}
        pair_dict[pair][nxt] += 1

    last_pair = tuple(opponent_history[-2:])
    if last_pair in pair_dict:
        predicted = max(pair_dict[last_pair], key=pair_dict[last_pair].get)
        return counter_move(predicted)

    freq = {"R":0, "P":0, "S":0}
    for m in opponent_history:
        freq[m] += 1
    most_used = max(freq, key=freq.get)

    return counter_move(most_used)
