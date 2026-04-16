import math                                                                                
import pygame

pygame.init()

# ================= WINDOW =================
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.display.set_caption("Football Game")

# ================= ASSETS =================
background = pygame.image.load("football_ground.png")

goalkeeper = pygame.image.load("goalkeeper.png").convert_alpha()
goalkeeper = pygame.transform.scale(goalkeeper, (100, 100))

football = pygame.image.load("football.png").convert_alpha()
football = pygame.transform.scale(football, (40, 40))

font = pygame.font.SysFont(None, 80)
goal_text = font.render("GOAL!", True, (255, 0, 0))

# ✅ ADDED: SAVE TEXT
save_text = font.render("SAVED!", True, (0, 0, 255))

# ================= GAME VARIABLES =================
# Ball
ball_start_x, ball_start_y = 750, 752
x, y = ball_start_x, ball_start_y
target_x, target_y = None, None

moving = False
waiting_to_reset = False

# Goalkeeper
gx, gy = 720, 430

# Speed
speed = 7

# Timer
reset_timer = 0

# ✅ ADDED: RESULT VARIABLE
result = None

clock = pygame.time.Clock()
running = True

# ================= is_save function =================
def is_save(ball_x, ball_y, gk_x, gk_y):
    dx = ball_x - gk_x
    dy = ball_y - gk_y
    distance = math.sqrt(dx**2 + dy**2)
    return distance < 50

# ================= MAIN LOOP =================
while running:
    # -------- EVENTS --------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # SHOOT ONLY ON KEY PRESS (NO REPEAT)
        if event.type == pygame.KEYDOWN and not moving and not waiting_to_reset:
            if event.key == pygame.K_d:   # RIGHT
                target_x, target_y = 860, 460
                moving = True

            elif event.key == pygame.K_a: # LEFT
                target_x, target_y = 630, 460
                moving = True

            elif event.key == pygame.K_w: # CENTER
                target_x, target_y = 750, 460
                moving = True

    # -------- CONTINUOUS KEYS --------
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:                                        
        gx -= 5
    if keys[pygame.K_RIGHT]:
        gx += 5

    # -------- BALL MOVEMENT --------
    if moving:
        dx = target_x - x
        dy = target_y - y
        distance = math.sqrt(dx**2 + dy**2)

        if distance > speed:
            x += speed * dx / distance
            y += speed * dy / distance
        else:
            # Ball reached target
            x, y = target_x, target_y
            moving = False
            waiting_to_reset = True
            reset_timer = pygame.time.get_ticks()

            #  UPDATED: CHECK SAVE WITH CENTER POINTS
            if is_save(x + 20, y + 20, gx + 50, gy + 50):
                result = "save"
            else:
                result = "goal"

    # -------- RESET AFTER DELAY --------
    if waiting_to_reset:
        if pygame.time.get_ticks() - reset_timer > 1000:
            x, y = ball_start_x, ball_start_y
            waiting_to_reset = False

            # ✅ RESET RESULT
            result = None

    # -------- DRAWING --------
    screen.blit(background, (0, 0))
    screen.blit(goalkeeper, (gx, gy))
    screen.blit(football, (x, y))

    # ✅ UPDATED: RESULT DISPLAY
    if result == "goal":
        screen.blit(goal_text, (650, 300))
    elif result == "save":
        screen.blit(save_text, (650, 300))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()