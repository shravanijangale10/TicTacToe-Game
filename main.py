import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.resizable(False, False)
        self.root.configure(bg="#f3f4f6")

        self.current_player = "X"
        self.board = [""] * 9
        self.game_over = False
        self.scores = {"X": 0, "O": 0, "Draw": 0}

        tk.Label(root, text="TIC TAC TOE", font=("Arial", 24, "bold"),
                 bg="#f3f4f6", fg="#1f2937").pack(pady=(18, 4))

        self.status = tk.Label(root, text="Player X's turn",
                               font=("Arial", 14, "bold"),
                               bg="#f3f4f6", fg="#374151")
        self.status.pack(pady=8)

        board_frame = tk.Frame(root, bg="#f3f4f6")
        board_frame.pack(padx=18, pady=8)

        self.buttons = []
        for i in range(9):
            button = tk.Button(
                board_frame, text="", font=("Arial", 28, "bold"),
                width=4, height=2, bg="white", fg="#2563eb",
                activebackground="#dbeafe", relief="raised",
                command=lambda index=i: self.make_move(index)
            )
            button.grid(row=i // 3, column=i % 3, padx=4, pady=4)
            self.buttons.append(button)

        self.score_label = tk.Label(
            root, text=self.score_text(), font=("Arial", 11),
            bg="#f3f4f6", fg="#4b5563"
        )
        self.score_label.pack(pady=10)

        controls = tk.Frame(root, bg="#f3f4f6")
        controls.pack(pady=(0, 18))

        tk.Button(controls, text="New Round", font=("Arial", 11, "bold"),
                  bg="#2563eb", fg="white", padx=12, pady=7,
                  command=self.reset_round).grid(row=0, column=0, padx=5)

        tk.Button(controls, text="Reset Scores", font=("Arial", 11, "bold"),
                  bg="#4b5563", fg="white", padx=12, pady=7,
                  command=self.reset_scores).grid(row=0, column=1, padx=5)

    def score_text(self):
        return (f"X: {self.scores['X']}    "
                f"O: {self.scores['O']}    "
                f"Draws: {self.scores['Draw']}")

    def make_move(self, index):
        if self.board[index] or self.game_over:
            return

        self.board[index] = self.current_player
        self.buttons[index].config(
            text=self.current_player,
            fg="#2563eb" if self.current_player == "X" else "#dc2626",
            disabledforeground="#2563eb" if self.current_player == "X" else "#dc2626",
            state="disabled"
        )

        winning_line = self.get_winning_line()
        if winning_line:
            self.game_over = True
            self.scores[self.current_player] += 1
            self.status.config(text=f"Player {self.current_player} wins!")
            for cell in winning_line:
                self.buttons[cell].config(bg="#bbf7d0")
            self.update_scores()
            messagebox.showinfo("Game Over", f"Player {self.current_player} wins!")
        elif all(self.board):
            self.game_over = True
            self.scores["Draw"] += 1
            self.status.config(text="It's a draw!")
            self.update_scores()
            messagebox.showinfo("Game Over", "The game is a draw!")
        else:
            self.current_player = "O" if self.current_player == "X" else "X"
            self.status.config(text=f"Player {self.current_player}'s turn")

    def get_winning_line(self):
        combinations = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)
        ]
        for line in combinations:
            a, b, c = line
            if self.board[a] and self.board[a] == self.board[b] == self.board[c]:
                return line
        return None

    def update_scores(self):
        self.score_label.config(text=self.score_text())

    def reset_round(self):
        self.board = [""] * 9
        self.current_player = "X"
        self.game_over = False
        self.status.config(text="Player X's turn")
        for button in self.buttons:
            button.config(text="", state="normal", bg="white")
        self.root.update_idletasks()

    def reset_scores(self):
        self.scores = {"X": 0, "O": 0, "Draw": 0}
        self.update_scores()
        self.reset_round()


if __name__ == "__main__":
    window = tk.Tk()
    game = TicTacToe(window)
    window.mainloop()
