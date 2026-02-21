from src.Engine.Core.SpriteConfig import SpriteConfig
from pygame.math import Vector2
from src.Engine.Core.MonoBehavior import MonoBehavior

class GameObject(MonoBehavior):
    def __init__(self, _pos, path = "assets/Textures/DefaultTexture.png", w = 100, h = 100):
        super().__init__(self)
        self.pos = Vector2(_pos)
        self.sprite = SpriteConfig(path, self, w, h)
        self.name = "name"

    def update(self):
        super().update()
        self.sprite.rect.center = self.pos

    def set_pos(self, pos):
        self.pos = pos

    def kill(self):
        self.sprite.kill()

