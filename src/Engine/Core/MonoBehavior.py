from pygame.math import Vector2
from src.Engine.Managers.InputManager import InputManager
from src.Engine.Core.Engine import Engine
from abc import ABC, abstractmethod

class MonoBehavior(ABC):
    Vector2 = Vector2
    def __init__(self, _game_object):
        self.gameObject = _game_object
        #self.pos = self.gameObject.pos
        self.deltaTime = 0
        self.engine = Engine.instance

    #@abstractmethod
    def update(self):
        self.deltaTime = self.engine.deltaTime

