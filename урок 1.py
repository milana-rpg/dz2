import pygame

pygame.init()

FPS = 60

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 700

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("")

background_img = pygame.image.load("img/pole.jpg")

clock = pygame.time.Clock()

dt = 0

class Projectile:
    def __init__(self, start_pos, target_pos):
        self.pos = pygame.Vector2(start_pos)
        self.target = pygame.Vector2(target_pos)
        self.speed = 600
        self.radius = 5
        self.active = True

    def update(self, dt):
        if not self.active:
            return

        direction = self.target - self.pos
        distance = direction.length()

        # достиг цели
        if distance < 10:
            self.active = False
            return

        if distance != 0:
            direction = direction.normalize()

        self.pos += direction * self.speed * dt

        # вылет за экран
        if (self.pos.x < 0 or self.pos.x > SCREEN_WIDTH or
            self.pos.y < 0 or self.pos.y > SCREEN_HEIGHT):
            self.active = False

    def draw(self, surface):
        if self.active:
            pygame.draw.circle(surface, "white", self.pos, self.radius)

class Player:
    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)
        self.radius = 50
        self.projectile = None
        self.dragging = False
        self.drag_offset = pygame.Vector2(0, 0)
        self.img_player = pygame.image.load("img/cool cat.png")
        self.img_player = pygame.transform.scale(self.img_player, (100, 100))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                mouse_pos = pygame.Vector2(event.pos)
                if (mouse_pos - self.pos).length() <= self.radius:
                    self.dragging = True
                    self.drag_offset = self.pos - mouse_pos

        if event.button == 3:
            if self.projectile is None or not self.projectile.active:
                self.projectile = Projectile(self.pos, event.pos)
        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                self.dragging = False

        if event.type == pygame.MOUSEMOTION:
            if self.dragging:
                mouse_pos = pygame.Vector2(event.pos)
                self.pos = mouse_pos + self.drag_offset

    def update(self, dt):
        if self.projectile:
            self.projectile.update(dt)
            if not self.projectile.active:
                self.projectile = None
                
        self.pos.x = max(0, min(self.pos.x, SCREEN_WIDTH))
        self.pos.y = max(0, min(self.pos.y, SCREEN_HEIGHT))

    def draw(self, surface):
        rect = self.img_player.get_rect(center=self.pos)
        surface.blit(self.img_player, rect)
        if self.projectile:
            self.projectile.draw(surface)


player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

running = True

while running:
    dt = clock.tick(FPS) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        player.handle_event(event)

    player.update(dt)

    screen.blit(background_img, (0, 0))
    player.draw(screen)

    pygame.display.flip()

pygame.quit()