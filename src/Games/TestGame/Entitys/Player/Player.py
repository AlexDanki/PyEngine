from asyncio.windows_events import NULL

from src.Engine.Core.GameObject import GameObject
from src.Games.TestGame.Entitys.Player.PlayerMove import PlayerMove
from src.Games.TestGame.Entitys.Player.PlayerShoot import PlayerShoot
#from pygame.math import Vector2

class Player(GameObject):
    def __init__(self,_game, pos, path, w = 45, h = 45):
        super().__init__( path, pos, w, h)
        self.speed = 100
        self.game = _game
        self.playerMove = PlayerMove(self)
        self.playerShoot = PlayerShoot(self, self.game)
        self.is_killed = False
        self.radius = 15


    def update(self):
        super().update()
        self.playerMove.update()
        self.playerShoot.update()

    def gizmos_circle(self):
        super().gizmos_circle()
        self.can_draw_circle = False
        self.draw_circle_radius = self.radius
        self.draw_circle_color = (61, 252, 3, 100)
