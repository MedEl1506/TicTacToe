import tkinter as tk
from tkinter import font, messagebox
import random

class TicTacToe(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Tic Tac Toe")
        self.current = "X"
        self.vs_ai = messagebox.askyesno("Game Mode", "Play vs AI?")
        self.cells = {}
        self._make_display()
        self._make_grid()

    def _make_display(self):
        self.label = tk.Label(self, text="Player X's turn", font=font.Font(size=20, weight="bold"))
        self.label.pack(pady=10)

    def _make_grid(self):
        frame = tk.Frame(self)
        frame.pack()
        for r in range(3):
            for c in range(3):
                btn = tk.Button(frame, text="", font=font.Font(size=36, weight="bold"),
                                width=3, height=2, command=lambda r=r, c=c: self._click(r, c))
                btn.grid(row=r, column=c, padx=5, pady=5)
                self.cells[(r, c)] = btn

    def _click(self, r, c):
        btn = self.cells[(r, c)]
        if btn["text"]:
            return
        btn["text"] = self.current
        btn["fg"] = "red" if self.current == "X" else "blue"

        if self._win(): return self._end(f"Player {self.current} wins!")
        if self._full(): return self._end("It's a tie!")

        self._switch()

        if self.vs_ai and self.current == "O":
            self.after(300, self._ai_move)

    def _ai_move(self):
        empty = [pos for pos, b in self.cells.items() if b["text"] == ""]
        if not empty: return
        r, c = random.choice(empty)
        self.cells[(r, c)]["text"] = "O"
        self.cells[(r, c)]["fg"] = "blue"
        if self._win(): return self._end("AI wins!")
        if self._full(): return self._end("It's a tie!")
        self._switch()

    def _switch(self):
        self.current = "O" if self.current == "X" else "X"
        self.label["text"] = f"Player {self.current}'s turn"

    def _win(self):
        b = [[self.cells[(r, c)]["text"] for c in range(3)] for r in range(3)]
        lines = [*b, *zip(*b), [b[i][i] for i in range(3)], [b[i][2-i] for i in range(3)]]
        return any(line[0] == line[1] == line[2] != "" for line in lines)

    def _full(self):
        return all(btn["text"] for btn in self.cells.values())

    def _end(self, msg):
        messagebox.showinfo("Game Over", msg)
        self.vs_ai = messagebox.askyesno("Game Mode", "Play vs AI?")
        for b in self.cells.values(): b["text"] = ""
        self.current = "X"
        self.label["text"] = "Player X's turn"

if __name__ == "__main__":
    TicTacToe().mainloop()
