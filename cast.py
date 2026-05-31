import pygame

from game_state import GameState
state = GameState()

class Cast:
    def __init__(self, start_pos, end_pos, state):
        self.start_pos = start_pos
        self.end_pos = end_pos
        self.state = state


    def bezier(self, p0, p1, p2, t):
        return (
            (1 - t) ** 2 * p0[0] +
            2 * (1 - t) * t * p1[0] +
            t ** 2 * p2[0],

            (1 - t) ** 2 * p0[1] +
            2 * (1 - t) * t * p1[1] +
            t ** 2 * p2[1]
        )


    def get_curve_strength(self):
        # loose line when waiting
        if self.state.hookset_possible:
            return 5     # almost straight (tight line)
        else:
            return 80    # big arc (casting / waiting)


    def draw(self, screen):
        p0 = self.start_pos
        p2 = self.end_pos

        # midpoint between start and end
        mx = (p0[0] + p2[0]) / 2
        my = (p0[1] + p2[1]) / 2

        curve_strength = self.get_curve_strength()

        # control point (this defines curvature)
        p1 = (mx, my - curve_strength)

        points = []

        # sample curve
        for i in range(20):
            t = i / 19
            points.append(self.bezier(p0, p1, p2, t))

        pygame.draw.lines(screen, "white", False, points, 1)