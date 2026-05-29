import pygame

class Player(pygame.sprite.Sprite):

    angle = 0

    def __init__(self):
        super().__init__()
        self.original_image = pygame.image.load("assets/player.png").convert_alpha()
        self.image = pygame.transform.scale(self.original_image, (300,250))
        self.rect = self.image.get_rect()
        self.rect.center = (400,300)

    def update(self):
        pass
