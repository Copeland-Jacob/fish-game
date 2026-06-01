import pygame
import random
from fish_data import FISH_TYPES
from game_state import GameState

state = GameState()

class Fish(pygame.sprite.Sprite):
    def __init__(self, species):
        super().__init__()
        data = FISH_TYPES[species]
        self.species = species
        self.value = data["value"]
        self.weight = random.uniform(data["weight_min"], data["weight_max"])
        self.weight = round(self.weight, 1)
        self.length = random.randint(data["length_min"], data["length_max"])
        self.image = pygame.image.load(data["image"]).convert_alpha()
        self.image = pygame.transform.scale(self.image, (130,80))

        state.money += self.value


        self.rect = self.image.get_rect()
        self.rect.center = (700, 500)

