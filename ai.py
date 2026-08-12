import copy


class AI2048:

    def __init__(self, game):
        self.game = game

    # ---------------------------------
    # Simulate a move without changing
    # the real game
    # ---------------------------------
    def simulate_move(self, direction):

        original_board = self.game.get_board_copy()
        original_score = self.game.score

        if direction == "LEFT":
            moved = self.game.move_left()

        elif direction == "RIGHT":
            moved = self.game.move_right()

        elif direction == "UP":
            moved = self.game.move_up()

        elif direction == "DOWN":
            moved = self.game.move_down()

        else:
            moved = False

        simulated_board = self.game.get_board_copy()

        # Restore original state
        self.game.set_board(original_board)
        self.game.score = original_score
        self.game.game_over = False
        self.game.won = False

        return moved, simulated_board

    # ---------------------------------
    # Count empty cells
    # ---------------------------------
    def empty_cells(self, board):

        return sum(
            1
            for row in board
            for value in row
            if value == 0
        )

    # ---------------------------------
    # Calculate monotonicity
    # ---------------------------------
    def monotonicity(self, board):

        score = 0

        for row in board:

            for i in range(len(row) - 1):

                if row[i] >= row[i + 1]:
                    score += 1
                else:
                    score -= 1

        for col in range(len(board)):

            for row in range(len(board) - 1):

                if board[row][col] >= board[row + 1][col]:
                    score += 1
                else:
                    score -= 1

        return score

    # ---------------------------------
    # Highest tile
    # ---------------------------------
    def highest_tile(self, board):

        return max(
            max(row)
            for row in board
        )

    # ---------------------------------
    # Evaluate board
    # ---------------------------------
    def evaluate(self, board):

        empty = self.empty_cells(board)

        monotonicity = self.monotonicity(board)

        highest = self.highest_tile(board)

        return (
            empty * 100
            + monotonicity * 10
            + highest
        )

    # ---------------------------------
    # Choose best move
    # ---------------------------------
    def best_move(self):

        directions = [
            "LEFT",
            "RIGHT",
            "UP",
            "DOWN"
        ]

        best_direction = None
        best_score = float("-inf")

        for direction in directions:

            moved, board = self.simulate_move(direction)

            if not moved:
                continue

            score = self.evaluate(board)

            if score > best_score:
                best_score = score
                best_direction = direction

        return best_direction