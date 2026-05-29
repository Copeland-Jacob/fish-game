import pygame
from player import Player
from cast import CastLine
from bobber import Bobber

pygame.init()
width = 1280
height = 720
screen = pygame.display.set_mode((width,height), vsync=1)
clock = pygame.time.Clock()
running = True

player = Player()
all_sprites = pygame.sprite.Group()
all_sprites.add(player)

water_tile = pygame.image.load("assets/water.png").convert()
water_tile = pygame.transform.scale(water_tile, (32,32))
water_tile_size = 32
water_rect = pygame.Rect(64,64, width-128, height-128)

grass_tile = pygame.image.load("assets/grass.png").convert()
grass_tile = pygame.transform.scale(grass_tile, (32,32))
grass_tile_arr = []
grass_tile_size = 32

current_cast = None
current_bobber = None

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.MOUSEBUTTONUP:
            if water_rect.collidepoint(event.pos):
                current_cast = CastLine((player.rect.centerx + 70, player.rect.centery - 70), event.pos)
                x,y = event.pos
                if current_bobber:
                    current_bobber.kill()
                current_bobber = Bobber((x, y + 10))
                all_sprites.add(current_bobber)

    for x in range(0, width, water_tile_size):
        for y in range(0, height, water_tile_size):
            screen.blit(grass_tile, (x, y))

    
    for x in range(64, width - 64, water_tile_size):
        for y in range(64, height - 64, water_tile_size):
            screen.blit(water_tile, (x, y))

    
            
    
    
    #Logic
    all_sprites.update()




    all_sprites.draw(screen)

    if current_cast:
        current_cast.draw(screen)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()