from src.Engine.Managers.InputManager import InputManager
from src.Engine.Managers.TimeManager import TimeManager

class EngineContext:
    def __init__(self):
        self.input = InputManager()
        self.time = TimeManager()
