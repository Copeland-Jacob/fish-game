class GameState:
    def __init__(self):
        self.has_bite = False
        self.fishing = False
        self.can_cast = True
        self.hookset_possible = False
        self.hookset_reaction_start = 0
        self.hookset_in_time = False 
        self.money = 0
