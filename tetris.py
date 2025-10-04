import tkinter as tk
import random

CELL_SIZE = 30
COLUMNS = 10
ROWS = 20
SPEED = 500  # milliseconds (ปรับให้ช้าลง)

SHAPES = [
    [[1, 1, 1, 1]],  # I
    [[1, 1], [1, 1]],  # O
    [[0, 1, 0], [1, 1, 1]],  # T
    [[1, 0, 0], [1, 1, 1]],  # L
    [[0, 0, 1], [1, 1, 1]],  # J
    [[1, 1, 0], [0, 1, 1]],  # S
    [[0, 1, 1], [1, 1, 0]],  # Z
]
COLORS = ['cyan', 'yellow', 'purple', 'orange', 'blue', 'green', 'red']

def rotate(shape):
    return [list(row) for row in zip(*shape[::-1])]

class Tetris:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=COLUMNS*CELL_SIZE, height=ROWS*CELL_SIZE, bg='black')
        self.canvas.pack()
        self.board = [[None for _ in range(COLUMNS)] for _ in range(ROWS)]
        self.score = 0
        self.game_over = False
        self.new_piece()
        self.root.bind('<Left>', lambda e: self.move(-1))
        self.root.bind('<Right>', lambda e: self.move(1))
        self.root.bind('<Down>', lambda e: self.drop())
        self.root.bind('<Up>', lambda e: self.rotate_piece())
        self.root.bind('<space>', lambda e: self.rotate_piece())  # Space bar หมุนบล็อก
        self.update()

    def new_piece(self):
        idx = random.randint(0, len(SHAPES)-1)
        self.shape = [row[:] for row in SHAPES[idx]]
        self.color = COLORS[idx]
        self.x = COLUMNS // 2 - len(self.shape[0]) // 2
        self.y = 0
        if self.collision(self.x, self.y, self.shape):
            self.game_over = True

    def collision(self, x, y, shape):
        for i, row in enumerate(shape):
            for j, cell in enumerate(row):
                if cell:
                    nx, ny = x + j, y + i
                    if nx < 0 or nx >= COLUMNS or ny < 0 or ny >= ROWS:
                        return True
                    if self.board[ny][nx]:
                        return True
        return False

    def freeze(self):
        for i, row in enumerate(self.shape):
            for j, cell in enumerate(row):
                if cell:
                    self.board[self.y + i][self.x + j] = self.color
        self.clear_lines()
        self.new_piece()

    def clear_lines(self):
        new_board = [row for row in self.board if any(cell is None for cell in row)]
        lines_cleared = ROWS - len(new_board)
        for _ in range(lines_cleared):
            new_board.insert(0, [None for _ in range(COLUMNS)])
        self.board = new_board
        self.score += lines_cleared

    def move(self, dx):
        if not self.game_over and not self.collision(self.x + dx, self.y, self.shape):
            self.x += dx
            self.draw()

    def drop(self):
        if not self.game_over and not self.collision(self.x, self.y + 1, self.shape):
            self.y += 1
            self.draw()
        else:
            self.freeze()

    def rotate_piece(self):
        if self.game_over:
            return
        new_shape = rotate(self.shape)
        if not self.collision(self.x, self.y, new_shape):
            self.shape = new_shape
            self.draw()

    def update(self):
        if not self.game_over:
            if not self.collision(self.x, self.y + 1, self.shape):
                self.y += 1
            else:
                self.freeze()
            self.draw()
            self.root.after(SPEED, self.update)
        else:
            self.draw()
            self.canvas.create_text(COLUMNS*CELL_SIZE//2, ROWS*CELL_SIZE//2, fill='red', font=('Arial', 24), text='Game Over')

    def draw(self):
        self.canvas.delete('all')
        # Draw board
        for y in range(ROWS):
            for x in range(COLUMNS):
                color = self.board[y][x]
                if color:
                    self.draw_cell(x, y, color)
        # Draw current piece
        for i, row in enumerate(self.shape):
            for j, cell in enumerate(row):
                if cell:
                    self.draw_cell(self.x + j, self.y + i, self.color)
        # Draw score
        self.canvas.create_text(60, 10, fill='white', font=('Arial', 12), text=f'Score: {self.score}')

    def draw_cell(self, x, y, color):
        x1 = x * CELL_SIZE
        y1 = y * CELL_SIZE
        x2 = x1 + CELL_SIZE
        y2 = y1 + CELL_SIZE
        self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline='gray')

if __name__ == '__main__':
    root = tk.Tk()
    root.title('Tetris')
    game = Tetris(root)
    root.mainloop()
