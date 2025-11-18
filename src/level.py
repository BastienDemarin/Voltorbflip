# Deal with the voltorbflip environnement

import random
import numpy as np
import polars as pl

data = [
    # Level, ×2s, ×3s, Voltorb, Coins
    (1, 3, 1, 6, 24),
    (1, 0, 3, 6, 27),
    (1, 5, 0, 6, 32),
    (1, 2, 2, 6, 36),
    (1, 4, 1, 6, 48),
    (2, 1, 3, 7, 54),
    (2, 6, 0, 7, 64),
    (2, 3, 2, 7, 72),
    (2, 0, 4, 7, 81),
    (2, 5, 1, 7, 96),
    (3, 2, 3, 8, 108),
    (3, 7, 0, 8, 128),
    (3, 4, 2, 8, 144),
    (3, 1, 4, 8, 162),
    (3, 6, 1, 8, 192),
    (4, 3, 3, 8, 216),
    (4, 0, 5, 8, 243),
    (4, 8, 0, 10, 256),
    (4, 5, 2, 10, 288),
    (4, 2, 4, 10, 324),
    (5, 7, 1, 10, 384),
    (5, 4, 3, 10, 432),
    (5, 1, 5, 10, 486),
    (5, 9, 0, 10, 512),
    (5, 6, 2, 10, 576),
    (6, 3, 4, 10, 648),
    (6, 0, 6, 10, 729),
    (6, 8, 1, 10, 768),
    (6, 5, 3, 10, 864),
    (6, 2, 5, 10, 972),
    (7, 7, 2, 10, 1152),
    (7, 4, 4, 10, 1296),
    (7, 1, 6, 13, 1458),
    (7, 9, 1, 13, 1536),
    (7, 6, 3, 10, 1728),
    (8, 0, 7, 10, 2187),
    (8, 8, 2, 10, 2304),
    (8, 5, 4, 10, 2592),
    (8, 2, 6, 10, 2916),
    (8, 7, 3, 10, 3456),
]

DF_LEVEL = pl.DataFrame(
    data,
    schema=["Level", "x2s", "x3s", "Voltorb", "Coins"],
    orient="row"
)

def generate_empty_board():
        board = np.ones([5,5], dtype = int)
        return board

def add_voltorb(board : np.array, num_voltorb : int):

        for i in range(num_voltorb):
                not_placed = True
                while not_placed:
                        voltorb_coordinate = random.sample([0, 1, 2, 3, 4], 2)
                        if board[voltorb_coordinate[0],voltorb_coordinate[1]] == 1:
                                board[voltorb_coordinate[0],voltorb_coordinate[1]] = 0
                                not_placed = False
        return board


def add_x2s(board : np.array, num_x2s : int):

        for i in range(num_x2s):
                not_placed = True
                while not_placed:
                        x2s_coordinate = random.sample([0, 1, 2, 3, 4], 2)
                        if board[x2s_coordinate[0],x2s_coordinate[1]] == 1:
                                board[x2s_coordinate[0],x2s_coordinate[1]] = 2
                                not_placed = False
        return board


def add_x3s(board : np.array, num_x3s : int):

        for i in range(num_x3s):
                not_placed = True
                while not_placed:
                        x3s_coordinate = random.sample([0, 1, 2, 3, 4], 2)
                        if board[x3s_coordinate[0],x3s_coordinate[1]] == 1:
                                board[x3s_coordinate[0],x3s_coordinate[1]] = 3

                                not_placed = False
        return board

def select_level(df : pl.DataFrame, difficulty : int):

        level = df.filter(pl.col("Level") == difficulty).sample(n=1)
        num_voltorb = level.select("Voltorb").item()
        num_x2s = level.select("x2s").item()
        num_x3s = level.select("x3s").item()
        coins = level.select("Coins").item()
        return num_voltorb, num_x2s, num_x3s, coins

def generate_board(difficulty : int):
        num_voltorb, num_x2s, num_x3s, coins = select_level(DF_LEVEL,difficulty)
        board = generate_empty_board()
        board = add_voltorb(board, num_voltorb)
        board = add_x2s(board, num_x2s)
        board = add_x3s(board, num_x3s)
        return board, coins

def generate_ints(board):
        row_values = np.sum(board,axis=1)
        col_values = np.sum(board,axis=0)

        voltorb_row_count = np.sum(board == 0, axis=1)
        voltorb_col_count = np.sum(board == 0, axis=0)

        return row_values, col_values, voltorb_row_count, voltorb_col_count

def generate_infos(board):
        row_values, col_values, voltorb_row_count, voltorb_col_count = generate_ints(board)
        infos = {}
        for i in range(5):
                infos[(0,i+1)] = [(str(col_values[i]), 65, 15), (str(voltorb_col_count[i]), 65, 55)]
                infos[(i+1,0)] = [(str(row_values[i]), 65, 15), (str(voltorb_row_count[i]), 65, 55)]

        return infos

def main():
        board = generate_board(5)
        print(board)
        print(generate_infos(board))


if __name__ == "__main__":
        main()


