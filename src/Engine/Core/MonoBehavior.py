import pygame.draw
from pygame.math import Vector2
from src.Engine.Managers.InputManager import InputManager
from src.Engine.Core.Engine import Engine
from pygame.math import Vector2
from abc import ABC, abstractmethod
from pygame.draw import circle

class MonoBehavior(ABC):
    Vector2 = Vector2
    def __init__(self, _game_object):
        self.gameObject = _game_object
        self.pos = Vector2(0, 0)
        self.deltaTime = 0
        self.engine = Engine.instance
        self.can_draw_circle = False
        self.draw_circle_radius = 100
        self.draw_circle_color = color=(255, 255, 255)

    #@abstractmethod
    def update(self):
        self.deltaTime = self.engine.deltaTime

    def gizmos_circle(self, radius = 0, color=(255, 255, 255, 128)):
        r = radius if radius != 0 else self.draw_circle_radius
        c = color if radius != 0 else self.draw_circle_color

        if self.can_draw_circle:
            # criar surface temporária com alfa
            temp_surface = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)
            pygame.draw.circle(temp_surface, c, (r, r), r)
            self.engine.window.blit(temp_surface, (self.gameObject.pos.x - r, self.gameObject.pos.y - r))
