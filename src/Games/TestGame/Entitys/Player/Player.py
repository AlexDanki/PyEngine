from asyncio.windows_events import NULL

from src.Engine.Core.GameObject import GameObject
from src.Games.TestGame.Entitys.Player.PlayerMove import PlayerMove
from src.Games.TestGame.Entitys.Player.PlayerShoot import PlayerShoot
#from pygame.math import Vector2

class Player(GameObject):
    def __init__(self, pos, path, _game = NULL, w = 100, h = 100):
        super().__init__( path, pos, w, h)
        self.speed = 200
        self.game = _game
        self.playerMove = PlayerMove(self)
        self.playerShoot = PlayerShoot(self, self.game)


    def update(self):
        super().update()
        self.playerMove.update()
        self.playerShoot.update()

