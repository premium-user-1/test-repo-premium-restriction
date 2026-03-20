import tkinter as tk
import random

CELL_SIZE = 30
COLS = 10
ROWS = 20

SHAPES = {
    'I': [[1, 1, 1, 1]],
    'O': [[1, 1], [1, 1]],
    'T': [[0, 1, 0], [1, 1, 1]],
    'S': [[0, 1, 1], [1, 1, 0]],
    'Z': [[1, 1, 0], [0, 1, 1]],
    'J': [[1, 0, 0], [1, 1, 1]],
    'L': [[0, 0, 1], [1, 1, 1]],
}

COLORS = {
    'I': 'cyan', 'O': 'yellow', 'T': 'purple', 'S': 'green', 'Z': 'red', 'J': 'blue', 'L': 'orange'
}

class Tetris:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=COLS*CELL_SIZE, height=ROWS*CELL_SIZE, bg='black')
        self.canvas.pack()
        self.board = [[None for _ in range(COLS)] for _ in range(ROWS)]
        self.score = 0
        self.game_over = False
        self.spawn_new_piece()
        self.root.bind('<Key>', self.handle_key)
        self.update()

    def spawn_new_piece(self):
        self.shape = random.choice(list(SHAPES.keys()))
        self.piece = SHAPES[self.shape]
        self.piece_color = COLORS[self.shape]
        self.piece_row = 0
        self.piece_col = COLS // 2 - len(self.piece[0]) // 2
        if self.collision(self.piece_row, self.piece_col, self.piece):
            self.game_over = True

    def collision(self, row, col, piece):
        for r, line in enumerate(piece):
            for c, cell in enumerate(line):
                if cell:
                    rr, cc = row + r, col + c
                    if rr < 0 or rr >= ROWS or cc < 0 or cc >= COLS:
                        return True
                    if self.board[rr][cc]:
                        return True
        return False

    def rotate(self):
        rotated = [list(row) for row in zip(*self.piece[::-1])]
        if not self.collision(self.piece_row, self.piece_col, rotated):
            self.piece = rotated

    def move(self, dr, dc):
        new_row = self.piece_row + dr
        new_col = self.piece_col + dc
        if not self.collision(new_row, new_col, self.piece):
            self.piece_row = new_row
            self.piece_col = new_col

    def drop(self):
        while not self.collision(self.piece_row + 1, self.piece_col, self.piece):
            self.piece_row += 1
        self.lock_piece()

    def lock_piece(self):
        for r, line in enumerate(self.piece):
            for c, cell in enumerate(line):
                if cell:
                    rr, cc = self.piece_row + r, self.piece_col + c
                    self.board[rr][cc] = self.piece_color
        self.clear_lines()
        self.spawn_new_piece()

    def clear_lines(self):
        new_board = [row for row in self.board if any(cell is None for cell in row)]
        cleared = ROWS - len(new_board)
        self.score += cleared
        for _ in range(cleared):
            new_board.insert(0, [None for _ in range(COLS)])
        self.board = new_board

    def handle_key(self, event):
        if self.game_over:
            return
        if event.keysym == 'Left':
            self.move(0, -1)
        elif event.keysym == 'Right':
            self.move(0, 1)
        elif event.keysym == 'Down':
            self.move(1, 0)
        elif event.keysym == 'Up':
            self.rotate()
        elif event.keysym == 'space':
            self.drop()

    def update(self):
        if not self.game_over:
            if not self.collision(self.piece_row + 1, self.piece_col, self.piece):
                self.piece_row += 1
            else:
                self.lock_piece()
        self.draw()
        if self.game_over:
            self.canvas.create_text(COLS*CELL_SIZE//2, ROWS*CELL_SIZE//2, text='GAME OVER', fill='white', font=('Arial', 24))
        else:
            self.root.after(300, self.update)

    def draw(self):
        self.canvas.delete('all')
        # Draw board
        for r in range(ROWS):
            for c in range(COLS):
                color = self.board[r][c]
                if color:
                    self.draw_cell(r, c, color)
        # Draw piece
        for r, line in enumerate(self.piece):
            for c, cell in enumerate(line):
                if cell:
                    self.draw_cell(self.piece_row + r, self.piece_col + c, self.piece_color)
        # Draw score
        self.canvas.create_text(60, 20, text=f'Score: {self.score}', fill='white', font=('Arial', 14))

    def draw_cell(self, row, col, color):
        x0 = col * CELL_SIZE
        y0 = row * CELL_SIZE
        x1 = x0 + CELL_SIZE
        y1 = y0 + CELL_SIZE
        self.canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline='gray')

if __name__ == '__main__':
    root = tk.Tk()
    root.title('Tetris')
    game = Tetris(root)
    root.mainloop()
