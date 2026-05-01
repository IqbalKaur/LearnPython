"""Simple terminal Tic-Tac-Toe game for two players."""


def print_board(board: list[str]) -> None:
    """Display the current game board."""
    print()
    for row in range(3):
        start = row * 3
        cells = [board[start + col] for col in range(3)]
        print(f" {cells[0]} | {cells[1]} | {cells[2]} ")
        if row < 2:
            print("---+---+---")
    print()


def check_winner(board: list[str], mark: str) -> bool:
    """Return True if the given mark has a winning line."""
    winning_lines = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    ]
    return any(board[a] == board[b] == board[c] == mark for a, b, c in winning_lines)


def is_draw(board: list[str]) -> bool:
    """Return True if no spaces remain."""
    return all(cell in ("X", "O") for cell in board)


def get_move(board: list[str], player: str) -> int:
    """Prompt player for a valid move and return board index."""
    while True:
        move = input(f"Player {player}, choose a cell (1-9): ").strip()
        if not move.isdigit():
            print("Please enter a number from 1 to 9.")
            continue

        pos = int(move) - 1
        if pos < 0 or pos > 8:
            print("That position is out of range. Try 1-9.")
            continue
        if board[pos] in ("X", "O"):
            print("That cell is already taken. Pick another one.")
            continue
        return pos


def play_game() -> None:
    """Run one full game of Tic-Tac-Toe."""
    board = [str(i) for i in range(1, 10)]
    current_player = "X"

    print("\nWelcome to Tic-Tac-Toe!")
    print("Take turns choosing a cell number.\n")

    while True:
        print_board(board)
        move = get_move(board, current_player)
        board[move] = current_player

        if check_winner(board, current_player):
            print_board(board)
            print(f"Player {current_player} wins!\n")
            return

        if is_draw(board):
            print_board(board)
            print("It's a draw!\n")
            return

        current_player = "O" if current_player == "X" else "X"


def main() -> None:
    """Entry point for replayable game session."""
    while True:
        play_game()
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
