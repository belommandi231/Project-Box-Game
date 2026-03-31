import pygame
import random
import sys

# Inisialisasi pygame
pygame.init()

# Ukuran layar
WIDTH = 600
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Game Tangkap Kotak - Login")

# Warna
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)

# Font
font_small = pygame.font.SysFont(None, 30)
font_title = pygame.font.SysFont(None, 50)

def login_screen():
    username = ""
    input_active = True
    
    while input_active:
        screen.fill(WHITE)
        
        # Judul
        title_text = font_title.render("LOGIN PLAYER", True, BLUE)
        screen.blit(title_text, (WIDTH // 2 - 120, 80))

        # Instruksi
        instr_text = font_small.render("Masukkan Nama & Tekan ENTER:", True, BLACK)
        screen.blit(instr_text, (WIDTH // 2 - 150, 160))

        # Box Input
        input_rect = pygame.Rect(WIDTH // 2 - 100, 200, 200, 40)
        pygame.draw.rect(screen, GRAY, input_rect)
        pygame.draw.rect(screen, BLACK, input_rect, 2)

        # Render Nama yang sedang diketik
        text_surface = font_small.render(username, True, BLACK)
        screen.blit(text_surface, (input_rect.x + 10, input_rect.y + 10))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN: # Jika tekan Enter
                    if username != "":
                        input_active = False # Masuk ke game
                elif event.key == pygame.K_BACKSPACE:
                    username = username[:-1]
                else:
                    # Batasi panjang nama agar tidak keluar kotak
                    if len(username) < 15:
                        username += event.unicode

        pygame.display.update()
    return username

# --- Jalankan Login ---
player_name = login_screen()

# --- Setting Game  ---
player_width = 80
player_height = 15
player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - 40
player_speed = 15 

box_size = 30
box_x = random.randint(0, WIDTH - box_size)
box_y = 0
box_speed = 5

score = 0
font = pygame.font.SysFont(None, 36)
clock = pygame.time.Clock()

running = True
while running:
    clock.tick(60)
    screen.fill(WHITE) 

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Kontrol keyboard
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_width:
        player_x += player_speed

    # Gerak kotak jatuh
    box_y += box_speed

    # Cek tabrakan
    if (box_y + box_size >= player_y and
        box_x + box_size >= player_x and
        box_x <= player_x + player_width):

        score += 1
        box_y = 0
        box_x = random.randint(0, WIDTH - box_size)
        box_speed += 0.5 

    # Jika kotak lewat
    if box_y > HEIGHT:
        text = font.render(f"GAME OVER, {player_name}!", True, BLACK)
        screen.blit(text, (WIDTH//2 - 150, HEIGHT//2))
        pygame.display.update()
        pygame.time.delay(2000)
        running = False

    # Gambar objek
    pygame.draw.rect(screen, BLUE, (player_x, player_y, player_width, player_height))
    pygame.draw.rect(screen, RED, (box_x, box_y, box_size, box_size))

    # Tampilkan skor dan Nama Player
    name_text = font.render(f"Player: {player_name}", True, BLACK)
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(name_text, (10, 10))
    screen.blit(score_text, (10, 40))

    pygame.display.update()

pygame.quit()
sys.exit()