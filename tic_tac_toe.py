"""Tic-Tac-Toe game with 2-player and 1-player (vs. AI) modes."""

from __future__ import annotations

import math
from typing import Optional


class TicTacToe:
    """Encapsulates the board state, rules, and AI for Tic-Tac-Toe."""

    WINNING_LINES: tuple[tuple[int, int, int], ...] = (
        (0, 1, 2),  # Top row
        (3, 4, 5),  # Middle row
        (6, 7, 8),  # Bottom row
        (0, 3, 6),  # Left column
        (1, 4, 7),  # Middle column
        (2, 5, 8),  # Right column
        (0, 4, 8),  # Diagonal top-left to bottom-right
        (2, 4, 6),  # Diagonal top-right to bottom-left
    )

    def __init__(self) -> None:
        self.board: list[str] = [" "] * 9
        self.current_player: str = "X"

    def reset(self) -> None:
        """Reset the board for a new round."""
        self.board = [" "] * 9
        self.current_player = "X"

    def available_moves(self) -> list[int]:
        """Return 0-based indices of empty squares."""
        return [i for i, cell in enumerate(self.board) if cell == " "]

    def make_move(self, position: int, player: Optional[str] = None) -> bool:
        """Place a mark at a 0-based board index. Returns True if valid."""
        if not 0 <= position < 9 or self.board[position] != " ":
            return False
        self.board[position] = player or self.current_player
        return True

    def switch_player(self) -> None:
        """Toggle between 'X' and 'O'."""
        self.current_player = "O" if self.current_player == "X" else "X"

    def check_winner(self) -> Optional[str]:
        """Return 'X' or 'O' if there is a winner, otherwise None."""
        for a, b, c in self.WINNING_LINES:
            if self.board[a] != " " and self.board[a] == self.board[b] == self.board[c]:
                return self.board[a]
        return None

    def is_draw(self) -> bool:
        """Return True if the board is full with no winner."""
        return self.check_winner() is None and " " not in self.board

    def best_ai_move(self, ai_mark: str = "O") -> int:
        """Choose the optimal move for `ai_mark` using Minimax."""
        human_mark = "X" if ai_mark == "O" else "O"

        # Fast path: take center on an empty board
        if len(self.available_moves()) == 9:
            return 4

        best_score = -math.inf
        best_move = -1

        for move in self.available_moves():
            self.board[move] = ai_mark
            score = self._minimax(depth=0, is_maximizing=False, ai_mark=ai_mark, human_mark=human_mark)
            self.board[move] = " "
            if score > best_score:
                best_score = score
                best_move = move

        return best_move

    def _minimax(self, depth: int, is_maximizing: bool, ai_mark: str, human_mark: str) -> float:
        winner = self.check_winner()
        if winner == ai_mark:
            return 10 - depth
        if winner == human_mark:
            return depth - 10
        if self.is_draw():
            return 0

        if is_maximizing:
            best = -math.inf
            for move in self.available_moves():
                self.board[move] = ai_mark
                best = max(best, self._minimax(depth + 1, False, ai_mark, human_mark))
                self.board[move] = " "
            return best

        best = math.inf
        for move in self.available_moves():
            self.board[move] = human_mark
            best = min(best, self._minimax(depth + 1, True, ai_mark, human_mark))
            self.board[move] = " "
        return best

    def format_board(self, show_numbers: bool = True) -> str:
        """Return a formatted string representation of the 3x3 board."""
        cells = [
            cell if cell != " " else (str(i + 1) if show_numbers else " ")
            for i, cell in enumerate(self.board)
        ]
        rows = [
            f" {cells[0]} | {cells[1]} | {cells[2]} ",
            f" {cells[3]} | {cells[4]} | {cells[5]} ",
            f" {cells[6]} | {cells[7]} | {cells[8]} ",
        ]
        return "\n---+---+---\n".join(rows)


def prompt_mode() -> str:
    """Ask the user to pick 1-player (vs AI) or 2-player mode."""
    while True:
        choice = input("Choose mode — (1) vs AI or (2) 2 Players: ").strip()
        if choice in {"1", "2"}:
            return choice
        print("Please enter 1 or 2.")


def prompt_move(game: TicTacToe) -> int:
    """Prompt the current human player for a valid move (1-9)."""
    while True:
        raw = input(f"Player {game.current_player}, enter a position (1-9): ").strip()
        if raw.isdigit():
            pos = int(raw) - 1
            if 0 <= pos < 9 and game.board[pos] == " ":
                return pos
        print("Invalid move. Choose an empty square from 1 to 9.")


def play_game() -> None:
    """Run the interactive Tic-Tac-Toe game loop."""
    print("=== Tic-Tac-Toe ===")
    game = TicTacToe()

    while True:
        game.reset()
        mode = prompt_mode()
        vs_ai = mode == "1"

        while True:
            print()
            print(game.format_board())
            print()

            if vs_ai and game.current_player == "O":
                move = game.best_ai_move("O")
                game.make_move(move, "O")
                print(f"AI (O) chose position {move + 1}.")
            else:
                move = prompt_move(game)
                game.make_move(move)

            winner = game.check_winner()
            if winner:
                print()
                print(game.format_board(show_numbers=False))
                print(f"\nPlayer {winner} wins!" if not (vs_ai and winner == "O") else "\nAI (O) wins!")
                break

            if game.is_draw():
                print()
                print(game.format_board(show_numbers=False))
                print("\nIt's a draw!")
                break

            game.switch_player()

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    play_game()
