import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title('Tic-Tac-Toe (OX)')
        self.current_player = 'X'
        self.board = ['' for _ in range(9)]
        self.buttons = []
        self.create_board()

    def create_board(self):
        for i in range(9):
            btn = tk.Button(self.root, text='', font=('Arial', 32), width=5, height=2,
                            command=lambda i=i: self.on_click(i))
            btn.grid(row=i//3, column=i%3)
            self.buttons.append(btn)
        reset_btn = tk.Button(self.root, text='รีเซ็ตเกม', font=('Arial', 14), command=self.reset_game)
        reset_btn.grid(row=3, column=0, columnspan=3, sticky='nsew')

    def on_click(self, idx):
        if self.board[idx] == '' and not self.check_winner():
            self.board[idx] = self.current_player
            self.buttons[idx]['text'] = self.current_player
            if self.check_winner():
                messagebox.showinfo('จบเกม', f'ผู้เล่น {self.current_player} ชนะ!')
            elif '' not in self.board:
                messagebox.showinfo('จบเกม', 'เสมอ!')
            else:
                self.current_player = 'O' if self.current_player == 'X' else 'X'

    def check_winner(self):
        wins = [
            [0,1,2], [3,4,5], [6,7,8], # rows
            [0,3,6], [1,4,7], [2,5,8], # cols
            [0,4,8], [2,4,6]           # diags
        ]
        for a,b,c in wins:
            if self.board[a] == self.board[b] == self.board[c] != '':
                return True
        return False

    def reset_game(self):
        self.board = ['' for _ in range(9)]
        for btn in self.buttons:
            btn['text'] = ''
        self.current_player = 'X'

if __name__ == '__main__':
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()
