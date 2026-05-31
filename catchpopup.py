import pygame

class CatchPopup:
    def __init__(self):
        self.active = False
        self.species_text = ""
        self.weight_text = ""
        self.length_text = ""
        self.value_text = ""
        self.image = None
        self.timer = 0
        self.font = pygame.font.Font(None, 48)

    def show(self, fish):
        print(fish.image)
        self.active = True
        self.timer = 250
        self.fish = fish
        self.species_text = f"You caught a {fish.species}!"
        self.weight_text = f"{fish.weight} lbs"
        self.length_text = f"{fish.length} inches"
        self.value_text = f"${fish.value}"
        self.image = fish.image
        self.image = pygame.transform.scale2x(self.image)


    def update(self):
        if self.active:
            self.timer -= 1

            if self.timer <= 0:
                self.active = False

    def draw(self, screen):
        if not self.active:
            return

        # Background box
        box = pygame.Rect(390, 160, 500, 300)
        pygame.draw.rect(screen, (171, 126, 76), box)
        pygame.draw.rect(screen, (51, 36, 33), box, 8)

        # Render text
        species = self.font.render(self.species_text, True, (255, 255, 255))
        weight = self.font.render(self.weight_text, True, (255, 255, 255))
        length = self.font.render(self.length_text, True, (255, 255, 255))
        value = self.font.render(self.value_text, True, (255, 255, 255))
        

        # Draw text
        screen.blit(species, (420, 200))
        screen.blit(weight, (420, 260))
        screen.blit(length, (420, 320))
        screen.blit(value, (420, 380))
        screen.blit(self.image, (600, 250))