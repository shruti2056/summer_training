import tkinter as tk
from tkinter import messagebox
import random

class Minesweeper:
    def __init__(self, rows, cols, mines, master):
        self.rows = rows
        self.cols = cols
        self.mines = mines
        self.master = master
        self.board = [['0' for _ in range(cols)] for _ in range(rows)]
        self.visible = [['.' for _ in range(cols)] for _ in range(rows)]
        self.flags = set()
        self.revealed_count = 0
        self.buttons = [[None for _ in range(cols)] for _ in range(rows)]
        self._place_mines()
        self._calculate_numbers()
        self.create_widgets()

    def _place_mines(self):
        mines_placed = 0
        while mines_placed < self.mines:
            r = random.randint(0, self.rows - 1)
            c = random.randint(0, self.cols - 1)
            if self.board[r][c] != '*':
                self.board[r][c] = '*'
                mines_placed += 1

    def _calculate_numbers(self):
        directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]
        for r in range(self.rows):
            for c in range(self.cols):
                if self.board[r][c] == '*':
                    continue
                count = 0
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < self.rows and 0 <= nc < self.cols and self.board[nr][nc] == '*':
                        count += 1
                self.board[r][c] = str(count)

    def create_widgets(self):
        for r in range(self.rows):
            for c in range(self.cols):
                btn = tk.Button(self.master, width=2, height=1,
                                command=lambda r=r, c=c: self.reveal(r, c))
                btn.bind('<Button-3>', lambda e, r=r, c=c: self.toggle_flag(r, c))
                btn.grid(row=r, column=c)
                self.buttons[r][c] = btn

    def _dfs(self, r, c):
        if not (0 <= r < self.rows and 0 <= c < self.cols):
            return
        if self.visible[r][c] != '.':
            return
        self.visible[r][c] = self.board[r][c]
        self.revealed_count += 1
        self.buttons[r][c].config(text=self.board[r][c], relief=tk.SUNKEN, state=tk.DISABLED)
        if self.board[r][c] == '0':
            directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]
            for dr, dc in directions:
                self._dfs(r + dr, c + dc)

    def reveal(self, r, c):
        if self.visible[r][c] != '.':
            return

        if (r, c) in self.flags:
            return

        if self.board[r][c] == '*':
            self.buttons[r][c].config(text='*', bg='red')
            self.show_mines()
            messagebox.showinfo("Game Over", "💥 You hit a mine! Game Over.")
            self.master.quit()
            return
        else:
            self._dfs(r, c)

        if self.is_won():
            self.show_mines()
            messagebox.showinfo("Congratulations", "🎉 You won!")
            self.master.quit()

    def toggle_flag(self, r, c):
        if self.visible[r][c] != '.':
            return
        if (r, c) in self.flags:
            self.flags.remove((r, c))
            self.buttons[r][c].config(text='')
        else:
            self.flags.add((r, c))
            self.buttons[r][c].config(text='F')

    def show_mines(self):
        for r in range(self.rows):
            for c in range(self.cols):
                if self.board[r][c] == '*':
                    self.buttons[r][c].config(text='*')

    def is_won(self):
        total_cells = self.rows * self.cols
        return self.revealed_count == total_cells - self.mines

def main():
    root = tk.Tk()
    root.title("Minesweeper - DSA + GUI")
    game = Minesweeper(rows=8, cols=8, mines=10, master=root)
    root.mainloop()

if __name__ == "__main__":
    main()
