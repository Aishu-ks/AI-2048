import random


class Game2048:

    SIZE = 4

    def __init__(self):
        self.board = [[0 for _ in range(self.SIZE)] for _ in range(self.SIZE)]
        self.score = 0
        self.game_over = False
        self.won = False

        self.add_random_tile()
        self.add_random_tile()

    # -----------------------------
    # Add a random tile
    # -----------------------------
    def add_random_tile(self):
        empty_cells = [
            (r, c)
            for r in range(self.SIZE)
            for c in range(self.SIZE)
            if self.board[r][c] == 0
        ]

        if not empty_cells:
            return

        r, c = random.choice(empty_cells)

        self.board[r][c] = 4 if random.random() < 0.1 else 2

    # -----------------------------
    # Compress a row
    # -----------------------------
    def compress(self, row):
        non_zero = [value for value in row if value != 0]
        non_zero += [0] * (self.SIZE - len(non_zero))
        return non_zero

    # -----------------------------
    # Merge a row
    # -----------------------------
    def merge(self, row):
        for i in range(self.SIZE - 1):
            if row[i] != 0 and row[i] == row[i + 1]:
                row[i] *= 2
                row[i + 1] = 0
                self.score += row[i]

                if row[i] == 2048:
                    self.won = True

        return row

    # -----------------------------
    # Move left
    # -----------------------------
    def move_left(self):
        moved = False

        for r in range(self.SIZE):

            original = self.board[r][:]

            row = self.compress(self.board[r])
            row = self.merge(row)
            row = self.compress(row)

            self.board[r] = row

            if original != row:
                moved = True

        if moved:
            self.add_random_tile()

        self.check_game_over()

        return moved

    # -----------------------------
    # Move right
    # -----------------------------
    def move_right(self):
        self.reverse_rows()

        moved = self.move_left()

        self.reverse_rows()

        return moved

    # -----------------------------
    # Move up
    # -----------------------------
    def move_up(self):
        self.transpose()

        moved = self.move_left()

        self.transpose()

        return moved

    # -----------------------------
    # Move down
    # -----------------------------
    def move_down(self):
        self.transpose()

        moved = self.move_right()

        self.transpose()

        return moved

    # -----------------------------
    # Reverse every row
    # -----------------------------
    def reverse_rows(self):
        for r in range(self.SIZE):
            self.board[r].reverse()

    # -----------------------------
    # Transpose matrix
    # -----------------------------
    def transpose(self):
        self.board = [list(row) for row in zip(*self.board)]

    # -----------------------------
    # Check game over
    # -----------------------------
    def check_game_over(self):

        # Empty cell means moves may still exist
        for row in self.board:
            if 0 in row:
                return False

        # Check horizontal merges
        for r in range(self.SIZE):
            for c in range(self.SIZE - 1):
                if self.board[r][c] == self.board[r][c + 1]:
                    return False

        # Check vertical merges
        for r in range(self.SIZE - 1):
            for c in range(self.SIZE):
                if self.board[r][c] == self.board[r + 1][c]:
                    return False

        self.game_over = True
        return True

    # -----------------------------
    # Get a copy of the board
    # -----------------------------
    def get_board_copy(self):
        return [row[:] for row in self.board]

    # -----------------------------
    # Set board
    # -----------------------------
    def set_board(self, board):
        self.board = [row[:] for row in board]