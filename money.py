import pygame


class Money:
    def __init__(self, state):
        self.game_state = state
        self.money = self.game_state.money
        self.font = pygame.font.Font(None, 48)

    
    def update(self):
        self.money = self.game_state.money

    def draw(self, screen):
        text = self.font.render(f"${self.money}", True, (255,255,255))
        screen.blit(text, (16,16))