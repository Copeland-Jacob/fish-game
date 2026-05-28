import pygame
from Player import Player

pygame.init()
screen = pygame.display.set_mode((1280,720), vsync=1)
clock = pygame.time.Clock()
running = True

player = Player()
all_sprites = pygame.sprite.Group()
all_sprites.add(player)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #Logic
    all_sprites.update()




    screen.fill("black")
    all_sprites.draw(screen)
    pygame.display.flip()

    clock.tick(60)

pygame.quit()