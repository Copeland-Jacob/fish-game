import pygame

class Player(pygame.sprite.Sprite):

    angle = 0

    def __init__(self):
        super().__init__()
        self.original_image = pygame.image.load("assets/boat.png").convert_alpha()
        self.image = self.original_image
        self.rect = self.image.get_rect()
        self.rect.center = (400,300)
        self.pos = pygame.math.Vector2(400,300)
        self.f_speed = 1
        self.b_speed = .5


    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.angle += 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.angle -= 1
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= self.f_speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += self.b_speed

        self.image = pygame.transform.rotate(self.original_image, self.angle)
        self.rect = self.image.get_rect(center=self.rect.center)
