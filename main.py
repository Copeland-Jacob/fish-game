import pygame
import time
import random
from player import Player
from cast import Cast
from bobber import Bobber
from game_state import GameState
from fish import Fish
from fish_data import FISH_TYPES
from catchpopup import CatchPopup
from money import Money

pygame.init()
pygame.font.init()
width = 1280
height = 720
screen = pygame.display.set_mode((width,height), vsync=1)
pygame.display.set_caption("Fish Game")
clock = pygame.time.Clock()
running = True

font = pygame.font.SysFont(None, 40)

state = GameState()
money = Money(state)
catch_popup = CatchPopup()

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
bite_timer = 0
last_time = 0

miss_text = font.render("Missed", True, (255,255,255))
miss_text_rect = miss_text.get_rect()
miss_text_rect.center = (width / 2, height / 2 - 30)
miss_text_timer = 0

def missFish():
    global current_cast, current_bobber, fishing, last_time, bite_timer, miss_text_timer
    state.has_bite = False
    state.fishing = False
    state.can_cast = True
    state.hookset_possible = False
    state.hookset_reaction_start = 0
    state.hookset_in_time = False
    current_cast = None
    state.can_cast = True
    current_bobber.kill()
    miss_text_timer = 90

def catchFish():
    global current_cast, current_bobber, fishing, last_time, bite_timer, FISH_TYPES
    state.has_bite = False
    state.fishing = False
    state.can_cast = True
    state.hookset_possible = False
    state.hookset_reaction_start = 0
    state.hookset_in_time = True
    current_cast = None
    state.can_cast = True
    current_bobber.kill()
    species = random.choice(list(FISH_TYPES.keys()))
    fish = Fish(species)
    state.money += fish.value
    catch_popup.show(fish)    

def castLine(event):
    global current_cast, current_bobber, fishing, last_time, bite_timer

    state.can_cast = False


    if water_rect.collidepoint(event.pos):
        current_cast = Cast(
        (player.rect.centerx + 70, player.rect.centery - 70),
        event.pos,
        state
        )    
        x,y = event.pos
        if current_bobber:
            current_bobber.kill()
        current_bobber = Bobber((x, y + 10), state)
        all_sprites.add(current_bobber)
        state.fishing = True
        last_time = time.time()
        bite_timer = random.uniform(1,5)


def getBite():
    global current_bobber
    state.has_bite = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.MOUSEBUTTONUP and state.can_cast and not catch_popup.active:
            castLine(event)

        if event.type == pygame.MOUSEBUTTONUP and state.hookset_possible:
            elapsed = pygame.time.get_ticks() - state.hookset_reaction_start

            if elapsed <= 1000:
                catchFish()
                
            else:
                missFish()

    for x in range(0, width, water_tile_size):
        for y in range(0, height, water_tile_size):
            screen.blit(grass_tile, (x, y))

    
    for x in range(64, width - 64, water_tile_size):
        for y in range(64, height - 64, water_tile_size):
            screen.blit(water_tile, (x, y))

    
            
    
    
    #Logic

    if miss_text_timer > 0:
        miss_text_timer -= 1
        if miss_text_timer > 70:
            miss_text_rect.centery -= 3
        elif miss_text_timer > 50:
            miss_text_rect.centery -= 2
        else:
            miss_text_rect.centery -= 1
        screen.blit(miss_text, miss_text_rect)

    if miss_text_timer <= 0:
        miss_text_rect.center = (width / 2, height / 3)


    if state.fishing:
        current_time = time.time()
        if current_time - last_time >= bite_timer:
            getBite()
            last_time = current_time
            bite_timer = random.uniform(1,5)

    catch_popup.update()
    money.update()

    

    all_sprites.update()




    all_sprites.draw(screen)


    catch_popup.draw(screen)
    money.draw(screen)

    if current_cast:
        current_cast.draw(screen)

    pygame.display.flip()

    clock.tick(60)






pygame.quit()