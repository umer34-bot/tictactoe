import tkinter as tk
from tkinter import messagebox


class TicTacToe:
    """Simple Tic Tac Toe GUI using Tkinter.

    - 3x3 grid of buttons
    - Two players: X and O (alternate turns)
    - Shows whose turn it is
    - Detects win and draw, shows popup message
    - Disables buttons after game ends
    - Restart button to reset the board
    """

    def __init__(self, root):
        self.root = root
        root.title("Tic Tac Toe")

        # Current player: starts with X
        self.current_player = "X"

        # Track game over state
        self.game_over = False

        # 3x3 board storage (None, 'X' or 'O')
        self.board = [[None for _ in range(3)] for _ in range(3)]

        # Create UI widgets
        self.status_label = tk.Label(root, text=f"Turn: {self.current_player}", font=("Arial", 14))
        self.status_label.grid(row=0, column=0, columnspan=3, pady=(10, 0))

        self.buttons = [[None for _ in range(3)] for _ in range(3)]

        for r in range(3):
            for c in range(3):
                btn = tk.Button(root, text="", width=6, height=3, font=("Arial", 24),
                                command=lambda r=r, c=c: self.on_click(r, c))
                btn.grid(row=r + 1, column=c, padx=5, pady=5)
                self.buttons[r][c] = btn

        # Restart button
        restart_btn = tk.Button(root, text="Restart", command=self.restart)
        restart_btn.grid(row=4, column=0, columnspan=3, pady=(5, 10))

    def on_click(self, row, col):
        """Handle a button click at (row, col)."""
        if self.game_over:
            return

        btn = self.buttons[row][col]

        # Only allow move on empty cell
        if btn["text"] == "":
            btn["text"] = self.current_player
            btn["state"] = "disabled"
            self.board[row][col] = self.current_player

            if self.check_winner():
                self.end_game(f"Player {self.current_player} wins!")
                return

            if self.check_draw():
                self.end_game("It's a draw!")
                return

            # Switch player
            self.current_player = "O" if self.current_player == "X" else "X"
            self.status_label["text"] = f"Turn: {self.current_player}"

    def check_winner(self):
        """Check for a winner. If found, highlight the winning buttons and return True."""
        b = self.board

        # Check rows and columns
        for i in range(3):
            # Row
            if b[i][0] and b[i][0] == b[i][1] == b[i][2]:
                self._highlight([(i, 0), (i, 1), (i, 2)])
                return True
            # Column
            if b[0][i] and b[0][i] == b[1][i] == b[2][i]:
                self._highlight([(0, i), (1, i), (2, i)])
                return True

        # Diagonals
        if b[0][0] and b[0][0] == b[1][1] == b[2][2]:
            self._highlight([(0, 0), (1, 1), (2, 2)])
            return True

        if b[0][2] and b[0][2] == b[1][1] == b[2][0]:
            self._highlight([(0, 2), (1, 1), (2, 0)])
            return True

        return False

    def check_draw(self):
        """Return True if all cells are filled and there is no winner."""
        for r in range(3):
            for c in range(3):
                if self.board[r][c] is None:
                    return False
        return True

    def _highlight(self, cells):
        """Highlight the winning cells."""
        for (r, c) in cells:
            self.buttons[r][c]["bg"] = "lightgreen"

    def end_game(self, message):
        """Disable all buttons and show a popup message."""
        self.game_over = True
        self.status_label["text"] = message

        # Disable all remaining buttons
        for r in range(3):
            for c in range(3):
                self.buttons[r][c]["state"] = "disabled"

        # Show a simple popup
        messagebox.showinfo("Game Over", message)

    def restart(self):
        """Reset the board to play again."""
        self.current_player = "X"
        self.game_over = False
        self.board = [[None for _ in range(3)] for _ in range(3)]
        self.status_label["text"] = f"Turn: {self.current_player}"

        for r in range(3):
            for c in range(3):
                btn = self.buttons[r][c]
                btn["text"] = ""
                btn["state"] = "normal"
                # Restore default background (cross-platform)
                btn["bg"] = self.root.cget('bg')


def main():
    root = tk.Tk()
    TicTacToe(root)
    root.mainloop()


if __name__ == "__main__":
    main()
