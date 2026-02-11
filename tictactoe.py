import pygame
import sys

pygame.init()


WIDTH, HEIGHT = 600, 600
LINE_WIDTH = 15
CELL_SIZE = WIDTH // 3
CIRCLE_RADIUS = CELL_SIZE // 3
CIRCLE_WIDTH = 15
CROSS_WIDTH = 20
CROSS_PADDING = 55


BG_COLOR = (28, 170, 156)
LINE_COLOR = (23, 145, 135)
CIRCLE_COLOR = (239, 231, 200)
CROSS_COLOR = (66, 66, 66)
WIN_LINE_COLOR = (220, 50, 50)
TEXT_COLOR = (255, 255, 255)


screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")


board = [[0] * 3 for _ in range(3)]
current_player = 1  
game_over = False
winner = None
font = pygame.font.SysFont("arial", 40)


def draw_lines():
    for i in range(1, 3):
        pygame.draw.line(screen, LINE_COLOR, (0, i * CELL_SIZE), (WIDTH, i * CELL_SIZE), LINE_WIDTH)
        pygame.draw.line(screen, LINE_COLOR, (i * CELL_SIZE, 0), (i * CELL_SIZE, HEIGHT), LINE_WIDTH)


def draw_figures():
    for row in range(3):
        for col in range(3):
            cx = col * CELL_SIZE + CELL_SIZE // 2
            cy = row * CELL_SIZE + CELL_SIZE // 2
            if board[row][col] == 2:
                pygame.draw.circle(screen, CIRCLE_COLOR, (cx, cy), CIRCLE_RADIUS, CIRCLE_WIDTH)
            elif board[row][col] == 1:
                start1 = (col * CELL_SIZE + CROSS_PADDING, row * CELL_SIZE + CROSS_PADDING)
                end1 = (col * CELL_SIZE + CELL_SIZE - CROSS_PADDING, row * CELL_SIZE + CELL_SIZE - CROSS_PADDING)
                start2 = (col * CELL_SIZE + CROSS_PADDING, row * CELL_SIZE + CELL_SIZE - CROSS_PADDING)
                end2 = (col * CELL_SIZE + CELL_SIZE - CROSS_PADDING, row * CELL_SIZE + CROSS_PADDING)
                pygame.draw.line(screen, CROSS_COLOR, start1, end1, CROSS_WIDTH)
                pygame.draw.line(screen, CROSS_COLOR, start2, end2, CROSS_WIDTH)


def check_winner():
    global game_over, winner
    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2] != 0:
            winner = board[row][0]
            game_over = True
            y = row * CELL_SIZE + CELL_SIZE // 2
            pygame.draw.line(screen, WIN_LINE_COLOR, (15, y), (WIDTH - 15, y), LINE_WIDTH)
            return

    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != 0:
            winner = board[0][col]
            game_over = True
            x = col * CELL_SIZE + CELL_SIZE // 2
            pygame.draw.line(screen, WIN_LINE_COLOR, (x, 15), (x, HEIGHT - 15), LINE_WIDTH)
            return

    if board[0][0] == board[1][1] == board[2][2] != 0:
        winner = board[0][0]
        game_over = True
        pygame.draw.line(screen, WIN_LINE_COLOR, (15, 15), (WIDTH - 15, HEIGHT - 15), LINE_WIDTH)
        return
    if board[0][2] == board[1][1] == board[2][0] != 0:
        winner = board[0][2]
        game_over = True
        pygame.draw.line(screen, WIN_LINE_COLOR, (WIDTH - 15, 15), (15, HEIGHT - 15), LINE_WIDTH)
        return

    if all(board[r][c] != 0 for r in range(3) for c in range(3)):
        game_over = True


def restart():
    global board, current_player, game_over, winner
    board = [[0] * 3 for _ in range(3)]
    current_player = 1
    game_over = False
    winner = None
    screen.fill(BG_COLOR)
    draw_lines()


screen.fill(BG_COLOR)
draw_lines()


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            col = event.pos[0] // CELL_SIZE
            row = event.pos[1] // CELL_SIZE
            if 0 <= row < 3 and 0 <= col < 3 and board[row][col] == 0:
                board[row][col] = current_player
                current_player = 2 if current_player == 1 else 1
                draw_figures()
                check_winner()

        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            restart()

    if game_over:
        if winner:
            label = "X wins!" if winner == 1 else "O wins!"
        else:
            label = "Draw!"
        text = font.render(f"{label}  Press R to restart", True, TEXT_COLOR)
        rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        pygame.draw.rect(screen, (0, 0, 0, 180), rect.inflate(20, 20))
        screen.blit(text, rect)

    pygame.display.update()
