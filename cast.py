import pygame

class CastLine:
    def __init__(self, start_pos, end_pos):
        self.start_pos = start_pos
        self.end_pos = end_pos

    def draw(self, screen):
        pygame.draw.line(screen, "black", self.start_pos, self.end_pos, width=1)