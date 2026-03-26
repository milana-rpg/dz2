
import pygame


pygame.init()


FPS = 60


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 700


screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("очень классная игра, которую надо выложить в стим")
background_img = pygame.image.load("img/pole.jpg")
screen.blit(background_img, (0, 0))
clock = pygame.time.Clock()
running = True


dt = 0


player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)

while running:

    screen.blit(background_img, (0, 0))


    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False


        if event.type == pygame.MOUSEBUTTONDOWN:
            print(f"Нажата кнопка: {event.button}")

            print(f"Позиция: {event.pos}")

        if event.type == pygame.MOUSEBUTTONUP:
            print(f"Отпущена кнопка: {event.button}")
            print(f"Позиция: {event.pos}")

    player = pygame.image.load("img/cool cat.png")
    screen.blit(player, (100, 100))
    #pygame.draw.circle(screen, "red", player_pos, 40)


    key = pygame.key.get_pressed()
    if key[pygame.K_w]:
        if player_pos.y >= 300 * dt: player_pos.y -= 300 * dt
    if key[pygame.K_s]:
        if player_pos.y <= screen.get_height() - 300 * dt: player_pos.y += 300 * dt
    if key[pygame.K_a]:
        if player_pos.x >= 300 * dt: player_pos.x -= 300 * dt
    if key[pygame.K_d]:
        if player_pos.x <= screen.get_width() - 300 * dt: player_pos.x += 300 * dt


    pygame.display.flip()


    dt = clock.tick(FPS) / 1000

pygame.quit()