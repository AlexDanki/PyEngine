from src.Engine.Core.GameObject import GameObject

class Enemy(GameObject):
    def __init__(self, pos, path, w = 100, h = 100):
        super().__init__(path, pos, w, h)

    def update(self):
        super().update()