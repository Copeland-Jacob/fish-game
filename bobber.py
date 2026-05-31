import pygame
from game_state import GameState
import time


class Bobber(pygame.sprite.Sprite):
    def __init__(self, pos, state):
        super().__init__()
        self.state = state
        self.image = pygame.image.load("assets/bobber/up.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (80,80))
        self.rect = self.image.get_rect()
        self.rect.center = (pos)
        self.frames = [
            pygame.transform.scale(
                pygame.image.load("assets/bobber/down-phase-1.png").convert_alpha(),
                (80, 80)
            ),
            pygame.transform.scale(
                pygame.image.load("assets/bobber/down-phase-2.png").convert_alpha(),
                (80, 80)
            ),
            pygame.transform.scale(
                pygame.image.load("assets/bobber/down-phase-3.png").convert_alpha(),
                (80, 80)
            ),
            
        ]

        self.frame = 0
        self.animation_start = None

    def update(self):
        if self.state.has_bite:
            if self.animation_start is None:
                self.animation_start = pygame.time.get_ticks()

            elapsed = pygame.time.get_ticks() - self.animation_start

            if elapsed > 400:
                self.image = self.frames[2]
            elif elapsed > 200:
                self.image = self.frames[1]
            else:
                self.image = self.frames[0]
                self.state.hookset_possible = True
                self.state.hookset_reaction_start = pygame.time.get_ticks()
                self.state.hookset_in_time = False 
