"""
8-in-1 AI Games with GUI (Tkinter)
File: 8-in-1_AI_games_gui.py
Description: Single-file Tkinter GUI wrapper for eight games.
 1. Tic-Tac-Toe (Minimax AI)
 2. Rock Paper Scissors (Adaptive AI)
 3. Guess the Number
 4. Hangman
 5. Blackjack (simplified)
 6. Nim (optimal-play AI)
 7. Dice Duel
 8. Quiz

Run: python 8-in-1_AI_games_gui.py
"""

import tkinter as tk
from tkinter import messagebox, simpledialog
import random
import time

# ------------------------ Utility ------------------------
ROOT = tk.Tk()
ROOT.title('8-in-1 AI Games (GUI)')
ROOT.geometry('480x420')

# Helper to center Toplevel windows
def center(win, w=400, h=300):
    ws = win.winfo_screenwidth()
    hs = win.winfo_screenheight()
    x = (ws - w) // 2
    y = (hs - h) // 2
    win.geometry(f"{w}x{h}+{x}+{y}")

# ------------------------ Game 1: Tic-Tac-Toe (Minimax AI) ------------------------
class TicTacToeGUI(tk.Toplevel):
    def __init__(self):
        super().__init__(ROOT)
        self.title('Tic-Tac-Toe')
        center(self, 300, 340)
        self.buttons = []
        self.board = [' '] * 9
        self.human = 'O'
        self.ai = 'X'
        self.create_widgets()
        # random who starts
        self.turn = 'ai' if random.random() < 0.5 else 'human'
        if self.turn == 'ai':
            self.after(300, self.ai_move)

    def create_widgets(self):
        frame = tk.Frame(self)
        frame.pack(pady=10)
        for i in range(9):
            b = tk.Button(frame, text=' ', width=6, height=3,
                          command=lambda i=i: self.on_click(i))
            b.grid(row=i//3, column=i%3)
            self.buttons.append(b)
        tk.Button(self, text='Reset', command=self.reset).pack(pady=8)

    def on_click(self, idx):
        if self.turn != 'human' or self.board[idx] != ' ':
            return
        self.board[idx] = self.human
        self.buttons[idx].config(text=self.human, state='disabled')
        if self.check_end():
            return
        self.turn = 'ai'
        self.after(200, self.ai_move)

    def winner(self, b=None):
        b = b or self.board
        lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
        for a,b_,c in lines:
            if b[a] == b[b_] == b[c] and b[a] != ' ':
                return b[a]
        if ' ' not in b:
            return 'Draw'
        return None

    def minimax(self, board, player):
        w = self.winner(board)
        if w == self.ai:
            return {'score': 1}
        elif w == self.human:
            return {'score': -1}
        elif w == 'Draw':
            return {'score': 0}
        moves = []
        for i in range(9):
            if board[i] == ' ':
                nb = board.copy()
                nb[i] = player
                result = self.minimax(nb, self.human if player == self.ai else self.ai)
                moves.append({'index': i, 'score': result['score']})
        if player == self.ai:
            return max(moves, key=lambda m: m['score'])
        else:
            return min(moves, key=lambda m: m['score'])

    def ai_move(self):
        if self.winner():
            return
        move = self.minimax(self.board.copy(), self.ai)['index']
        self.board[move] = self.ai
        self.buttons[move].config(text=self.ai, state='disabled')
        self.turn = 'human'
        self.check_end()

    def check_end(self):
        w = self.winner()
        if w:
            if w == 'Draw':
                messagebox.showinfo('Result', 'Draw')
            else:
                messagebox.showinfo('Result', f"Winner: {'You' if w==self.human else 'AI'}")
            for b in self.buttons:
                b.config(state='disabled')
            return True
        return False

    def reset(self):
        self.board = [' '] * 9
        for b in self.buttons:
            b.config(text=' ', state='normal')
        self.turn = 'ai' if random.random() < 0.5 else 'human'
        if self.turn == 'ai':
            self.after(300, self.ai_move)

# ------------------------ Game 2: Rock Paper Scissors (Adaptive) ------------------------
class RPSGUI(tk.Toplevel):
    def __init__(self):
        super().__init__(ROOT)
        self.title('Rock Paper Scissors')
        center(self, 360, 220)
        self.history = []
        self.score = {'you':0,'ai':0,'draws':0}
        self.create_widgets()

    def create_widgets(self):
        tk.Label(self, text='Choose:').pack(pady=6)
        frm = tk.Frame(self)
        frm.pack()
        for m in ['rock','paper','scissors']:
            tk.Button(frm, text=m.capitalize(), width=10,
                      command=lambda m=m: self.play_round(m)).pack(side='left', padx=6)
        self.label = tk.Label(self, text='Result will appear here')
        self.label.pack(pady=10)
        tk.Button(self, text='Reset Score', command=self.reset).pack()

    def predict(self):
        if not self.history:
            return random.choice(['rock','paper','scissors'])
        freq = {m:self.history.count(m) for m in ['rock','paper','scissors']}
        return max(freq, key=freq.get)

    def counter(self, pred):
        counters = {'rock':'paper','paper':'scissors','scissors':'rock'}
        return counters[pred]

    def play_round(self, user):
        self.history.append(user)
        pred = self.predict()
        ai_move = self.counter(pred)
        if user == ai_move:
            self.score['draws'] += 1
            res = 'Draw'
        elif (user=='rock' and ai_move=='scissors') or (user=='paper' and ai_move=='rock') or (user=='scissors' and ai_move=='paper'):
            self.score['you'] += 1
            res = 'You win'
        else:
            self.score['ai'] += 1
            res = 'AI wins'
        self.label.config(text=f'You: {user} | AI: {ai_move} --> {res}\nScore You:{self.score["you"]} AI:{self.score["ai"]} Draws:{self.score["draws"]}')

    def reset(self):
        self.history.clear(); self.score={'you':0,'ai':0,'draws':0}
        self.label.config(text='Result will appear here')

# ------------------------ Game 3: Guess the Number ------------------------
class GuessNumberGUI(tk.Toplevel):
    def __init__(self):
        super().__init__(ROOT)
        self.title('Guess the Number')
        center(self, 360, 220)
        self.low, self.high = 1, 100
        self.secret = random.randint(self.low, self.high)
        self.attempts = 0
        tk.Label(self, text=f'I picked a number between {self.low} and {self.high}.').pack(pady=8)
        self.entry = tk.Entry(self)
        self.entry.pack()
        tk.Button(self, text='Guess', command=self.guess).pack(pady=6)
        self.label = tk.Label(self, text='')
        self.label.pack()
        tk.Button(self, text='New Game', command=self.new_game).pack(pady=6)

    def guess(self):
        try:
            g = int(self.entry.get())
        except ValueError:
            self.label.config(text='Enter an integer')
            return
        self.attempts += 1
        if g < self.secret:
            self.label.config(text='Too low')
        elif g > self.secret:
            self.label.config(text='Too high')
        else:
            messagebox.showinfo('Correct', f'Correct! Attempts: {self.attempts}')

    def new_game(self):
        self.secret = random.randint(self.low, self.high)
        self.attempts = 0
        self.entry.delete(0,'end')
        self.label.config(text='')

# ------------------------ Game 4: Hangman ------------------------
WORDS = ['python','computer','science','hangman','challenge','program','algorithm','variable','function','integer']
class HangmanGUI(tk.Toplevel):
    def __init__(self):
        super().__init__(ROOT)
        self.title('Hangman')
        center(self, 420, 260)
        self.word = random.choice(WORDS)
        self.guessed = set()
        self.lives = 6
        self.create_widgets()

    def create_widgets(self):
        self.shown = tk.Label(self, text='')
        self.shown.pack(pady=8)
        self.info = tk.Label(self, text='')
        self.info.pack()
        entry_frm = tk.Frame(self)
        entry_frm.pack(pady=6)
        self.entry = tk.Entry(entry_frm, width=5)
        self.entry.pack(side='left')
        tk.Button(entry_frm, text='Guess', command=self.guess).pack(side='left', padx=6)
        tk.Button(self, text='New Word', command=self.new_word).pack(pady=6)
        self.update_display()

    def update_display(self):
        shown_text = ' '.join([c if c in self.guessed else '_' for c in self.word])
        self.shown.config(text=shown_text)
        self.info.config(text=f'Lives: {self.lives} | Guessed: {" ".join(sorted(self.guessed))}')
        if all(c in self.guessed for c in self.word):
            messagebox.showinfo('Won', f'You won! Word: {self.word}')

    def guess(self):
        g = self.entry.get().strip().lower()
        self.entry.delete(0,'end')
        if not g or len(g) != 1 or not g.isalpha():
            return
        if g in self.guessed:
            return
        self.guessed.add(g)
        if g not in self.word:
            self.lives -= 1
            if self.lives <= 0:
                messagebox.showinfo('Lost', f'Out of lives. Word was: {self.word}')
        self.update_display()

    def new_word(self):
        self.word = random.choice(WORDS)
        self.guessed = set(); self.lives = 6
        self.update_display()

# ------------------------ Game 5: Blackjack (Simplified) ------------------------
class BlackjackGUI(tk.Toplevel):
    def __init__(self):
        super().__init__(ROOT)
        self.title('Blackjack')
        center(self, 420, 320)
        self.deck = []
        self.player = []
        self.dealer = []
        self.create_widgets()
        self.new_game()

    def create_widgets(self):
        self.player_lbl = tk.Label(self, text='')
        self.player_lbl.pack(pady=6)
        self.dealer_lbl = tk.Label(self, text='')
        self.dealer_lbl.pack(pady=6)
        btn_frm = tk.Frame(self)
        btn_frm.pack(pady=6)
        tk.Button(btn_frm, text='Hit', command=self.hit).pack(side='left', padx=8)
        tk.Button(btn_frm, text='Stand', command=self.stand).pack(side='left')
        tk.Button(self, text='New Game', command=self.new_game).pack(pady=6)

    def build_deck(self):
        ranks = list(range(2,11)) + ['J','Q','K','A']
        self.deck = ranks * 4
        random.shuffle(self.deck)

    def card_value(self, card):
        if isinstance(card, int):
            return card
        if card in ['J','Q','K']:
            return 10
        return 11

    def hand_value(self, hand):
        total = 0; aces=0
        for c in hand:
            v = self.card_value(c)
            total += v
            if c == 'A': aces += 1
        while total>21 and aces:
            total -= 10; aces -= 1
        return total

    def new_game(self):
        self.build_deck(); self.player=[self.deck.pop(), self.deck.pop()]; self.dealer=[self.deck.pop(), self.deck.pop()]
        self.update_labels()

    def update_labels(self):
        self.player_lbl.config(text=f'Player: {self.player} Value={self.hand_value(self.player)}')
        self.dealer_lbl.config(text=f'Dealer: [{self.dealer[0]}, ?]')

    def hit(self):
        self.player.append(self.deck.pop())
        if self.hand_value(self.player) > 21:
            messagebox.showinfo('Bust', 'You busted!')
            self.update_labels(); return
        self.update_labels()

    def stand(self):
        while self.hand_value(self.dealer) < 17:
            self.dealer.append(self.deck.pop())
        pv = self.hand_value(self.player); dv = self.hand_value(self.dealer)
        result = ''
        if dv > 21 or pv > dv:
            result = 'You win!'
        elif pv == dv:
            result = 'Push (draw)'
        else:
            result = 'You lose.'
        messagebox.showinfo('Result', f'{result}\nDealer: {self.dealer} Value={dv}')
        self.update_labels()

# ------------------------ Game 6: Nim (Optimal AI) ------------------------
class NimGUI(tk.Toplevel):
    def __init__(self):
        super().__init__(ROOT)
        self.title('Nim')
        center(self, 420, 240)
        self.piles = [3,4,5]
        self.turn = 'you' if random.random()<0.5 else 'ai'
        self.create_widgets()
        self.update_display()
        if self.turn == 'ai':
            self.after(500, self.ai_move)

    def create_widgets(self):
        self.lbl = tk.Label(self, text='')
        self.lbl.pack(pady=8)
        frm = tk.Frame(self)
        frm.pack()
        self.pile_vars = []
        for i in range(3):
            v = tk.StringVar(value=str(self.piles[i]))
            self.pile_vars.append(v)
            tk.Label(frm, text=f'Pile {i+1}').grid(row=0, column=i)
            tk.Entry(frm, textvariable=v, width=4, state='disabled').grid(row=1, column=i)
        tk.Button(self, text='Remove from pile', command=self.remove_from_pile).pack(pady=6)

    def update_display(self):
        self.lbl.config(text=f'Piles: {self.piles} | Turn: {self.turn}')
        for i,v in enumerate(self.pile_vars): v.set(str(self.piles[i]))

    def nim_sum(self):
        r=0
        for p in self.piles: r ^= p
        return r

    def ai_move(self):
        ns = self.nim_sum()
        if ns == 0:
            for i,p in enumerate(self.piles):
                if p>0:
                    self.piles[i]-=1; break
        else:
            for i,p in enumerate(self.piles):
                target = p ^ ns
                if target < p:
                    remove = p - target
                    self.piles[i] -= remove; break
        self.turn = 'you'
        self.update_display()
        if not any(p>0 for p in self.piles):
            messagebox.showinfo('Game over', 'AI took last - AI wins')

    def remove_from_pile(self):
        if self.turn != 'you': return
        pile = simpledialog.askinteger('Pile', 'Pile number (1-3):', parent=self, minvalue=1, maxvalue=3)
        if pile is None: return
        amt = simpledialog.askinteger('Amount', 'How many to remove:', parent=self, minvalue=1, maxvalue=self.piles[pile-1])
        if amt is None: return
        self.piles[pile-1] -= amt
        if not any(p>0 for p in self.piles):
            messagebox.showinfo('Game over', 'You took last - You win')
            self.update_display(); return
        self.turn = 'ai'
        self.update_display()
        self.after(400, self.ai_move)

# ------------------------ Game 7: Dice Duel ------------------------
class DiceDuelGUI(tk.Toplevel):
    def __init__(self):
        super().__init__(ROOT)
        self.title('Dice Duel')
        center(self, 360, 240)
        self.rounds = 5
        self.current = 0
        self.score = {'you':0,'ai':0}
        self.create_widgets()

    def create_widgets(self):
        self.lbl = tk.Label(self, text='Press Roll to start')
        self.lbl.pack(pady=12)
        tk.Button(self, text='Roll', command=self.roll).pack()
        self.score_lbl = tk.Label(self, text='Score You:0 AI:0')
        self.score_lbl.pack(pady=8)

    def roll(self):
        if self.current >= self.rounds:
            messagebox.showinfo('Done', 'All rounds played')
            return
        you = random.randint(1,6); ai = random.randint(1,6)
        self.current += 1
        if you>ai: self.score['you']+=1
        elif ai>you: self.score['ai']+=1
        self.lbl.config(text=f'Round {self.current}: You {you} | AI {ai}')
        self.score_lbl.config(text=f'Score You:{self.score["you"]} AI:{self.score["ai"]}')
        if self.current == self.rounds:
            if self.score['you']>self.score['ai']: res='You win the duel!'
            elif self.score['ai']>self.score['you']: res='AI wins the duel'
            else: res='Tie'
            messagebox.showinfo('Result', res)

# ------------------------ Game 8: Quiz ------------------------
QUIZ = [
    {'q':'What is the capital of France?','a':['paris']},
    {'q':'2+2*3 = ?','a':['8']},
    {'q':'Which language is this program written in?','a':['python']}
]
class QuizGUI(tk.Toplevel):
    def __init__(self):
        super().__init__(ROOT)
        self.title('Quick Quiz')
        center(self, 420, 260)
        self.index = 0
        self.score = 0
        self.create_widgets()

    def create_widgets(self):
        self.q_lbl = tk.Label(self, text='')
        self.q_lbl.pack(pady=12)
        self.entry = tk.Entry(self)
        self.entry.pack()
        tk.Button(self, text='Submit', command=self.submit).pack(pady=8)
        tk.Button(self, text='Restart', command=self.restart).pack()
        self.update_question()

    def update_question(self):
        if self.index >= len(QUIZ):
            messagebox.showinfo('Done', f'Final score: {self.score}/{len(QUIZ)}')
            return
        self.q_lbl.config(text=f'{self.index+1}. {QUIZ[self.index]["q"]}')
        self.entry.delete(0,'end')

    def submit(self):
        ans = self.entry.get().strip().lower()
        if ans in QUIZ[self.index]['a']:
            self.score += 1
        self.index += 1
        self.update_question()

    def restart(self):
        self.index = 0; self.score = 0; self.update_question()

# ------------------------ Main Menu ------------------------
FRAME = tk.Frame(ROOT)
FRAME.pack(pady=12)

tk.Label(FRAME, text='8-in-1 AI Games', font=('Arial', 16)).pack(pady=6)
btns = [
    ('1. Tic-Tac-Toe', TicTacToeGUI),
    ('2. Rock Paper Scissors', RPSGUI),
    ('3. Guess the Number', GuessNumberGUI),
    ('4. Hangman', HangmanGUI),
    ('5. Blackjack', BlackjackGUI),
    ('6. Nim', NimGUI),
    ('7. Dice Duel', DiceDuelGUI),
    ('8. Quiz', QuizGUI),
]
for text, cls in btns:
    tk.Button(FRAME, text=text, width=28, command=lambda cls=cls: cls()).pack(pady=4)

tk.Button(ROOT, text='Quit', command=ROOT.quit).pack(pady=8)

if __name__ == '__main__':
    ROOT.mainloop()
