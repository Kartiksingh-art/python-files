"""Snake and Ladder game in Python (CLI with visual 10x10 board)."""

import random
from dataclasses import dataclass, field


DEFAULT_SNAKES: dict[int, int] = {
    99: 54,
    95: 72,
    92: 51,
    83: 19,
    73: 1,
    69: 33,
    64: 36,
    59: 17,
    48: 9,
    44: 22,
}

DEFAULT_LADDERS: dict[int, int] = {
    4: 25,
    13: 46,
    33: 49,
    42: 63,
    50: 69,
    62: 81,
    74: 92,
    80: 98,
}

PLAYER_SYMBOLS = ["P1", "P2", "P3", "P4"]


@dataclass
class Player:
    """Represents a player in the Snake and Ladder game."""

    name: str
    symbol: str
    is_bot: bool = False
    position: int = 0
    turns_taken: int = 0


@dataclass
class TurnResult:
    """Outcome of a single dice roll and move."""

    player: Player
    dice: int
    start_pos: int
    end_pos: int
    event: str = ""
    won: bool = False
    extra_turn: bool = False


@dataclass
class SnakeAndLadderGame:
    """Core game engine for Snake and Ladder."""

    players: list[Player]
    snakes: dict[int, int] = field(default_factory=lambda: dict(DEFAULT_SNAKES))
    ladders: dict[int, int] = field(default_factory=lambda: dict(DEFAULT_LADDERS))
    board_size: int = 100
    current_index: int = 0
    winner: Player | None = None

    def roll_dice(self) -> int:
        """Roll a standard 6-sided die."""
        return random.randint(1, 6)

    def current_player(self) -> Player:
        """Return the player whose turn it currently is."""
        return self.players[self.current_index]

    def step(self, dice: int | None = None) -> TurnResult:
        """Execute one turn for the current player and advance turn if needed."""
        if self.winner is not None:
            raise RuntimeError("Game is already over.")

        player = self.current_player()
        roll = self.roll_dice() if dice is None else dice
        player.turns_taken += 1
        start_pos = player.position
        target = start_pos + roll
        event = ""

        if target > self.board_size:
            end_pos = start_pos
            event = f"Needs {self.board_size - start_pos} to finish; stays at {start_pos}."
        else:
            end_pos = target
            if end_pos in self.ladders:
                dest = self.ladders[end_pos]
                event = f"Ladder! Climbed from {end_pos} -> {dest}."
                end_pos = dest
            elif end_pos in self.snakes:
                dest = self.snakes[end_pos]
                event = f"Snake! Slid from {end_pos} -> {dest}."
                end_pos = dest

        player.position = end_pos
        won = end_pos == self.board_size
        extra_turn = (roll == 6) and not won

        if won:
            self.winner = player
        elif not extra_turn:
            self.current_index = (self.current_index + 1) % len(self.players)

        return TurnResult(
            player=player,
            dice=roll,
            start_pos=start_pos,
            end_pos=end_pos,
            event=event,
            won=won,
            extra_turn=extra_turn,
        )

    def render_board(self) -> str:
        """Render the 10x10 zig-zag Snake and Ladder board as text."""
        positions: dict[int, list[str]] = {}
        for p in self.players:
            if p.position > 0:
                positions.setdefault(p.position, []).append(p.symbol)

        lines: list[str] = []
        border = "+" + "--------+" * 10
        lines.append(border)

        for row_from_top in range(10):
            row_index = 9 - row_from_top
            base = row_index * 10
            if row_index % 2 == 0:
                squares = [base + col + 1 for col in range(10)]
            else:
                squares = [base + 10 - col for col in range(10)]

            cells: list[str] = []
            for sq in squares:
                if sq in positions:
                    label = ",".join(positions[sq])
                elif sq in self.ladders:
                    label = f"{sq} L^"
                elif sq in self.snakes:
                    label = f"{sq} Sv"
                else:
                    label = str(sq)
                cells.append(f" {label:<6} ")
            lines.append("|" + "|".join(cells) + "|")
            lines.append(border)

        return "\n".join(lines)


def setup_players() -> list[Player]:
    """Prompt the user to configure 1 to 4 players."""
    while True:
        raw = input("Enter number of human players (1-4): ").strip()
        if raw.isdigit() and 1 <= int(raw) <= 4:
            human_count = int(raw)
            break
        print("Please enter a number between 1 and 4.")

    players: list[Player] = []
    for i in range(human_count):
        name = input(f"Enter name for Player {i + 1} [Player {i + 1}]: ").strip()
        if not name:
            name = f"Player {i + 1}"
        players.append(Player(name=name, symbol=PLAYER_SYMBOLS[i]))

    if human_count == 1:
        players.append(Player(name="Computer", symbol=PLAYER_SYMBOLS[1], is_bot=True))
        print("Added Computer as Player 2 (P2).")

    return players


def play_game() -> None:
    """Run the interactive CLI Snake and Ladder game."""
    print("=" * 45)
    print("          SNAKE AND LADDER")
    print("=" * 45)
    print("Ladders: L^   |   Snakes: Sv   |   Roll 6 = Bonus Turn\n")

    players = setup_players()
    game = SnakeAndLadderGame(players=players)

    while game.winner is None:
        print("\n" + game.render_board())
        status = "  |  ".join(f"{p.symbol} ({p.name}): {p.position}" for p in game.players)
        print(f"\nPositions: {status}")

        player = game.current_player()
        if player.is_bot:
            print(f"\n{player.name}'s turn ({player.symbol})...")
        else:
            cmd = input(f"\n{player.name}'s turn ({player.symbol}). Press Enter to roll (or 'q' to quit): ").strip().lower()
            if cmd == "q":
                print("Game ended by player.")
                return

        result = game.step()
        print(
            f"{result.player.name} rolled a {result.dice}: "
            f"{result.start_pos} -> {result.end_pos}"
        )
        if result.event:
            print(f"  -> {result.event}")
        if result.extra_turn:
            print(f"  -> Rolled a 6! {result.player.name} gets an extra turn!")

    print("\n" + game.render_board())
    print(f"\nCongratulations! {game.winner.name} ({game.winner.symbol}) won in {game.winner.turns_taken} turns!")


if __name__ == "__main__":
    play_game()
