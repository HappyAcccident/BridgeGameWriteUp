import networkx as nx
from collections import defaultdict
from collections import Counter
import numpy as np
import matplotlib as plt

def rotate_positions(positions):
    # Calculate the center of the frame (mean of x and y)
    center = np.mean(list(positions.values()), axis=0)
    
    # Rotate positions
    rotated_positions = {}
    for node, (x, y) in positions.items():
        x_rot = y - center[1] + center[0]
        y_rot = -x + center[0] + center[1]
        rotated_positions[node] = (x_rot, y_rot)
    
    return rotated_positions

def flip_positions(positions):
    # Calculate the vertical center (mean of x values)
    x_values = [pos[0] for pos in positions.values()]
    center_x = np.mean(x_values)
    
    # Flip x-coordinates about the vertical center
    flipped_positions = {}
    for node, (x, y) in positions.items():
        flipped_positions[node] = (2 * center_x - x, y)
    
    return flipped_positions

def draw_board(state):
    positions = {
    0: (-1, 1),
    1: (0, 2),
    2: (0, 1),
    3: (0, 0),
    4: (1, 2),
    5: (1, 1),
    6: (1, 0),
    7: (2, 2),
    8: (2, 1),
    9: (2, 0),
    10: (3, 2),
    11: (3, 1),
    12: (3, 0),
    13: (4, 1)
    }

    # Rotate the positions of P by 90 degrees
    positions_O = rotate_positions(positions)

    # Plot both graphs P and O on the same frame
    plt.figure(figsize=(8, 6))

    # Plot graph P
    nx.draw(state[0], pos=positions, with_labels=True, node_color="skyblue", node_size=800, font_size=10, font_weight="bold")

    # Plot graph O (rotated graph)
    nx.draw(state[1], pos=positions_O, with_labels=True, node_color="lightcoral", node_size=800, font_size=10, font_weight="bold")

    # Add title and show the plot
    plt.title("Graphs P and O on the Same Frame (P in Skyblue, O in Lightcoral)")
    plt.show()

G = nx.Graph()

G.add_nodes_from([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13])

G.add_weighted_edges_from([(0, 1, 1),
                           (0, 2, 1),
                           (0, 3, 1),
                           
                           (1, 2, 1),
                           (1, 4, 1),
                           
                           (2, 3, 1),
                           (2, 5, 1),
                           
                           (3, 6, 1),
                           
                           (4, 5, 1),
                           (4, 7, 1),
                           
                           (5, 6, 1),
                           (5, 8, 1),
                           
                           (6, 9, 1),
                           
                           (7, 8, 1),
                           (7, 10, 1),
                           
                           (8, 9, 1),
                           (8, 11, 1),
                           
                           (9, 12, 1),
                           
                           (10, 11, 1),
                           (10, 13, 1),
                           
                           (11, 12, 1),
                           (11, 13, 1),
                           
                           (12, 13, 1)])

P = nx.Graph()

P.add_nodes_from([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13])

P.add_weighted_edges_from([(0, 1, 1),
                           (0, 2, 1),
                           (0, 3, 1),
                           
                           (1, 2, 1),
                           (1, 4, 1),
                           
                           (2, 3, 1),
                           (2, 5, 1),
                           
                           (3, 6, 1),
                           
                           (4, 5, 1),
                           (4, 7, 1),
                           
                           (5, 6, 1),
                           (5, 8, 0),
                           
                           (6, 9, 1),
                           
                           (7, 8, 1),
                           (7, 10, 1),
                           
                           (8, 9, 1),
                           (8, 11, 999),
                           
                           (9, 12, 1),
                           
                           (10, 11, 1),
                           (10, 13, 1),
                           
                           (11, 12, 1),
                           (11, 13, 1),
                           
                           (12, 13, 1)])

O = nx.Graph()

O.add_nodes_from([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13])

O.add_weighted_edges_from([(0, 1, 1),
                           (0, 2, 1),
                           (0, 3, 1),
                           
                           (1, 2, 1),
                           (1, 4, 1),
                           
                           (2, 3, 1),
                           (2, 5, 1),
                           
                           (3, 6, 1),
                           
                           (4, 5, 1),
                           (4, 7, 1),
                           
                           (5, 6, 1),
                           (5, 8, 999),
                           
                           (6, 9, 0),
                           
                           (7, 8, 1),
                           (7, 10, 1),
                           
                           (8, 9, 1),
                           (8, 11, 1),
                           
                           (9, 12, 1),
                           
                           (10, 11, 1),
                           (10, 13, 1),
                           
                           (11, 12, 1),
                           (11, 13, 1),
                           
                           (12, 13, 1)])

p_wins = 0
o_wins = 0

moves = [(1, 4), (4, 7), (7, 10),
            (4, 5), (7, 8),
         (2, 5), (5, 8), (8, 11),
            (5, 6), (8, 9),
         (3, 6), (6, 9), (9, 12)]

dict = {(1, 4) : (1, 4),
        (2, 5) : (4, 7),
        (3, 6) : (7, 10),
        (4, 7) : (2, 5),
        (5, 8) : (5, 8),
        (6, 9) : (8, 11),
        (7, 10) : (3, 6),
        (8, 11) : (6, 9),
        (9, 12) : (9, 12),
        
        (4, 5) : (4, 5),
        (5, 6) : (7, 8),
        (7, 8): (5, 6),
        (8, 9) : (8, 9)}

#done
def taken(state, player, move):
    try:
        if dict[move] == 0:
            return True
    except:
        None
    
    if player == "p":
        if state[0].get_edge_data(move[0], move[1], 'weight') == 0 or state[1].get_edge_data(dict[move][0], dict[move][1], 'weight') == 999:
            return True
    else:
        if state[1].get_edge_data(move[0], move[1], 'weight') == 0 or state[0].get_edge_data(dict[move][0], dict[move][1], 'weight') == 999:
            return True
    return False

#done
def path_exists(state, player):
    if player == "p":
        if nx.shortest_path_length(state[0], 0, 13, weight='weight') == 2:
            return True
        return False
    if player == "o":
        if nx.shortest_path_length(state[1], 0, 13, weight='weight') == 2:
            return True
        return False
    return False

#done
def add_win_to_opp(player):
    global p_wins, o_wins
    if player == "p":
        o_wins += 1
    else:
        p_wins += 1

#done
def opp_player(player):
    if player == "p":
        return "o"
    else:
        return "p"

#done
def possible_moves(state, player):
    if player =="p":
        return algorithm_moves(state, "p")
    else:
        return all_possible_moves(state, "o")

#done
def algorithm_moves(state, player):
    shortest_paths_p = refactor_p_paths(list(nx.all_shortest_paths(state[0], 0, 13, 'weight')))
    shortest_paths_o = convert_o_paths_to_p_paths(list(nx.all_shortest_paths(state[1], 0, 13, 'weight')))
    shortest_paths = shortest_paths_p + shortest_paths_o
    return most_frequent_pairs(state, shortest_paths)

#done
def most_frequent_pairs(state, paths):
    flat_list = [pair for sublist in paths for pair in sublist if not taken(state, "p", pair)]
    pair_counts = Counter(flat_list)
    
    # Find the highest frequency count
    if pair_counts:
        max_count = max(pair_counts.values())
    else:
        return []  # No pairs if all are taken

    # Get all tuples that have the maximum count
    most_frequent = [pair for pair, count in pair_counts.items() if count == max_count]
    
    return most_frequent

#done
def convert_o_paths_to_p_paths(o_paths):
    p_moves = []
    count = -1
    for o_path in o_paths:
        count += 1
        p_moves.append([])
        for i in range(1, len(o_path) - 2):
            p_move = tuple(sorted(dict[(o_path[i], o_path[i+1])]))
            p_moves[count].append(p_move)
    return p_moves

#done
def refactor_p_paths(p_paths):
    new_p_paths = []
    for path in p_paths:
        new_p_paths.append(convert_path(path))
    return new_p_paths



#done
def convert_path(path):
    trimmed_path = path[1:-1]
    converted_path = [tuple(sorted((trimmed_path[i], trimmed_path[i + 1]))) for i in range(len(trimmed_path) - 1)]
    return converted_path

#done
def all_possible_moves(state, player):
    list_of_moves = []
    for move in moves:
        if not taken(state, player, move):
            list_of_moves.append(move)
    return list_of_moves


#done
def make_move(state, move, player):
    if player == "p":
        state[0].add_edge(move[0], move[1], weight=0)
        state[1].add_edge(dict[move][0], dict[move][1], weight=999)
    else:
        state[0].add_edge(dict[move][0], dict[move][1], weight=0)
        state[1].add_edge(move[0], move[1], weight=999)
    return (state[0], state[1])

#done
def explore(state, player):
    if (path_exists(state, opp_player(player))):
        add_win_to_opp(player)
        draw_board(state)
        
        print(p_wins)
        print(o_wins)
    else:
        for move in possible_moves(state, player):
            new_state = make_move(state, move, player)
            explore(new_state, opp_player(player))

state0 = (P, O)

explore(state0, "o")