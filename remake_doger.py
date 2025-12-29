import pygame
import random
from sys import exit
# ---------------- INIT ----------------
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Doger Remake")
clock = pygame.time.Clock()
# ---------------- ASSETS ----------------
BG = pygame.transform.scale(pygame.image.load("space.jpg"), (WIDTH, HEIGHT))
player_surf = pygame.transform.scale(
    pygame.image.load("2.spaceship.png").convert_alpha(),(80,70)
)
player = player_surf.get_rect(midbottom= (WIDTH // 2, HEIGHT))
enemy_surf = pygame.transform.scale(
    pygame.image.load("2.enemy spaceship.png").convert_alpha(),(80,60)
)
font = pygame.font.SysFont("comicsans",30)
# ---------------- ENEMIES ----------------
enemy_rect = []
ENEMY_BASE_SPEED = 3
def spawn_enemies():
    for _ in range(4):
        x = random.randint(0,WIDTH - 80)
        y = random.randint(-600,-60)
        rect = enemy_surf.get_rect(topleft= (x,y))
        enemy_rect.append(rect)
spawn_enemies()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    # -------- PLAYER MOVE --------
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= 5
    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.x += 5
    # -------- TIME --------
    time_survived = pygame.time.get_ticks()//1000
    enemy_speed = ENEMY_BASE_SPEED + time_survived // 5
    # -------- ENEMY MOVE --------
    for enemy in enemy_rect:
        enemy.y += enemy_speed
        if enemy.top > HEIGHT:
            enemy.x = random.randint(0,WIDTH - 80)
            enemy.y = random.randint(-600,-60)
        if player.colliderect(enemy):
            screen.fill("red")
            text = font.render(f"You survived {time_survived} seconds!", True, "white")
            text_rect = text.get_rect(center = (WIDTH // 2, HEIGHT // 2))
            screen.blit(text,text_rect)
            pygame.display.update()
            pygame.time.delay(3000)
            exit()
    screen.blit(BG,(0,0))
    screen.blit(player_surf,player)
    screen.blit(font.render(f"Time Survived: {time_survived}s",True,"white"),(10,10))
    for enemy in enemy_rect:
        screen.blit(enemy_surf,enemy)
    pygame.display.update()
    clock.tick(60)