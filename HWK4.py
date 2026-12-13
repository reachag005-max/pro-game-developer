import pygame

pygame.init()

# Window setup
WIDTH, HEIGHT = 800, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Platform Jumper")
clock = pygame.time.Clock()
FPS = 60

# Colors
BG_TOP = (30, 41, 59)
BG_BOTTOM = (15, 23, 42)
PLAYER_COLOR = (56, 189, 248)
PLATFORM_COLOR = (34, 197, 94)
GROUND_COLOR = (71, 85, 105)
TEXT_COLOR = (241, 245, 249)

# Physics constants
GRAVITY = 0.65
JUMP_FORCE = -13.5
MOVE_SPEED = 5

# Player setup
player = pygame.Rect(80, 300, 34, 34)
player_vx = 0.0
player_vy = 0.0
on_ground = False

# Stationary platforms (platforms stop falling and stay fixed in place)
platforms = [
    {"rect": pygame.Rect(0, 440, 800, 40), "color": GROUND_COLOR},
    {"rect": pygame.Rect(140, 350, 160, 18), "color": PLATFORM_COLOR},
    {"rect": pygame.Rect(360, 275, 170, 18), "color": PLATFORM_COLOR},
    {"rect": pygame.Rect(580, 205, 160, 18), "color": PLATFORM_COLOR},
    {"rect": pygame.Rect(240, 150, 150, 18), "color": PLATFORM_COLOR},
]

font = pygame.font.SysFont(None, 24)
running = True

while running:
    clock.tick(FPS)

    # Event handling (no sys.exit() needed)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and on_ground:
                player_vy = JUMP_FORCE
                on_ground = False

    # Horizontal movement
    keys = pygame.key.get_pressed()
    player_vx = 0
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player_vx -= MOVE_SPEED
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player_vx += MOVE_SPEED

    player.x += int(player_vx)
    if player.left < 0:
        player.left = 0
    if player.right > WIDTH:
        player.right = WIDTH

    # Gravity pulls the player down
    player_vy += GRAVITY
    prev_bottom = player.bottom
    player.y += int(player_vy)
    on_ground = False

    # Landing check on stationary platforms
    for plat in platforms:
        rect = plat["rect"]
        within_x = player.right > rect.left and player.left < rect.right
        crossed_top = player_vy >= 0 and prev_bottom <= rect.top + 6 and player.bottom >= rect.top
        if within_x and crossed_top:
            player.bottom = rect.top
            player_vy = 0
            on_ground = True

    # Keep player inside bottom of screen
    if player.bottom > HEIGHT:
        player.bottom = HEIGHT
        player_vy = 0
        on_ground = True

    # Draw gradient-like background bands
    screen.fill(BG_BOTTOM)
    pygame.draw.rect(screen, BG_TOP, (0, 0, WIDTH, HEIGHT // 2))

    # Draw platforms and player
    for plat in platforms:
        pygame.draw.rect(screen, plat["color"], plat["rect"], border_radius=4)

    pygame.draw.rect(screen, PLAYER_COLOR, player, border_radius=6)

    # Instructions text
    hint = font.render("Space: Jump | Left/Right or A/D: Move", True, TEXT_COLOR)
    screen.blit(hint, (16, 14))

    pygame.display.flip()

pygame.quit()

