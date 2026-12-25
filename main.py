import random
import tkinter as tk
from tkinter import ttk

WIN_LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]


def outcome(board):
    for a,b,c in WIN_LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    return 'Draw' if all(board) else None


def minimax(board, turn, depth=0):
    result = outcome(board)
    if result:
        return (10-depth if result == 'O' else depth-10 if result == 'X' else 0, None)
    options = []
    for i, value in enumerate(board):
        if not value:
            board[i] = turn
            score, _ = minimax(board, 'X' if turn == 'O' else 'O', depth+1)
            board[i] = ''
            options.append((score, i))
    return max(options) if turn == 'O' else min(options)


class Game:
    def __init__(self, root):
        self.root = root
        root.title('Крестики-нолики')
        root.geometry('420x560')
        root.minsize(360, 500)
        root.configure(bg='#101b2d')
        self.board = [''] * 9
        self.finished = False
        self.scores = {'X':0, 'O':0, 'Draw':0}
        self.mode = tk.StringVar(value='Против компьютера')
        self.level = tk.StringVar(value='Сложный')
        self.turn = 'X'
        tk.Label(root, text='Крестики-нолики', bg='#101b2d', fg='white', font=('Segoe UI', 23, 'bold')).pack(pady=(20,10))
        options = tk.Frame(root, bg='#101b2d'); options.pack(pady=5)
        ttk.Combobox(options, textvariable=self.mode, values=['Против компьютера','Два игрока'], state='readonly', width=19).grid(row=0,column=0,padx=5)
        ttk.Combobox(options, textvariable=self.level, values=['Лёгкий','Сложный'], state='readonly', width=12).grid(row=0,column=1,padx=5)
        self.mode.trace_add('write', lambda *_: self.reset())
        self.grid = tk.Frame(root, bg='#101b2d'); self.grid.pack(pady=20)
        self.buttons = []
        for i in range(9):
            btn = tk.Button(self.grid, text='', font=('Segoe UI', 36, 'bold'), width=3, height=1, bg='#24334d', fg='#29aaff', activebackground='#344967', relief='flat', command=lambda i=i:self.play(i))
            btn.grid(row=i//3,column=i%3,padx=4,pady=4,sticky='nsew')
            self.buttons.append(btn)
        self.status = tk.Label(root,text='Ход: X',font=('Segoe UI',15,'bold'),bg='#101b2d',fg='#f2f5fa'); self.status.pack(pady=4)
        self.score_label = tk.Label(root,bg='#101b2d',fg='#d1dae8',font=('Segoe UI',11)); self.score_label.pack(pady=4)
        tk.Button(root,text='Новая игра',command=self.reset,bg='#2378f5',fg='white',font=('Segoe UI',12,'bold'),relief='flat',padx=24,pady=8).pack(pady=12)
        self.update_score()

    def update_score(self):
        self.score_label.config(text=f"X: {self.scores['X']}    O: {self.scores['O']}    Ничьи: {self.scores['Draw']}")

    def reset(self):
        self.board = ['']*9; self.turn='X'; self.finished=False
        for btn in self.buttons: btn.config(text='',state='normal')
        self.status.config(text='Ход: X',fg='#f2f5fa')

    def play(self, i):
        if self.finished or self.board[i]: return
        self.move(i)
        if not self.finished and self.mode.get() == 'Против компьютера':
            self.root.after(180,self.computer_move)

    def move(self,i):
        self.board[i]=self.turn
        self.buttons[i].config(text=self.turn,fg='#29aaff' if self.turn=='X' else '#ff7662')
        result=outcome(self.board)
        if result:
            self.finished=True; self.scores[result]+=1; self.update_score()
            self.status.config(text='Ничья!' if result=='Draw' else f'Победил {result}!',fg='#65e4a4')
        else:
            self.turn='O' if self.turn=='X' else 'X'
            self.status.config(text=f'Ход: {self.turn}')

    def computer_move(self):
        if self.finished or self.turn != 'O': return
        free=[i for i,v in enumerate(self.board) if not v]
        if not free: return
        index=random.choice(free) if self.level.get()=='Лёгкий' else minimax(self.board,'O')[1]
        self.move(index)


if __name__=='__main__':
    window=tk.Tk()
    Game(window)
    window.mainloop()
