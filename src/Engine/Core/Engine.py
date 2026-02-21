import sys

from src.Engine.Managers.TimeManager import TimeManager
from src.Engine.Managers.InputManager import InputManager
from src.Engine.Core.EngineContext import EngineContext

import pygame

class Engine:
    instance = None
    def __init__(self, _width, _height, window_name):
        Engine.instance = self
        self.context = EngineContext()
        self.width = _width
        self.height = _height
        self.clock = pygame.time.Clock()
        self.isRunning = True
        self.deltaTime = 0

        self.inity_pygame()
        self.game = None

    def inity_pygame(self):
        pygame.init()
        self.sprite_group = pygame.sprite.Group()
        self.clock = pygame.time.Clock()
        self.window = pygame.display.set_mode((self.width, self.height))

    def inity_game(self, game):
        self.game = game
        pygame.display.set_caption(self.game.name)

    def process_event(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.isRunning = False

    def update(self):
        self.game.update()

    def draw(self):
        self.window.fill("black")
        #           | | |
        # Draw Here v v v
        self.sprite_group.draw(self.window)
        self.game.draw()

        # End Draw----------------
        pygame.display.flip()

    def close(self):
        pygame.quit()
        sys.exit()

    def add_entities(self, entity):
        #self.entities.append(entity)
        self.sprite_group.add(entity.sprite)

    def calculate_delta_time(self):
        self.context.time.calculate_deltaTime()
        self.deltaTime = self.context.time.deltaTime
        if self.deltaTime > 0.05: self.deltaTime = 0.05