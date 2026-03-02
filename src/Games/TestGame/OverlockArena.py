from asyncio.windows_events import NULL

from src.Games.TestGame.Entitys.Player.Player import Player
from src.Games.TestGame.Entitys.Enemies.Enemy import Enemy
from src.Games.TestGame.Entitys.Projetil.Projectil import Projectil
from src.Games.Game import Game
from pygame.math import Vector2

class OverlockArena(Game):
    def __init__(self, _name):
        super().__init__(_name)
        self.all_enemies = []
        self.player = NULL

    def inity_game(self):

        self.player = Player(self, "assets/Textures/PossivelPersonagem_1.png", Vector2(250, 0))
        self.enemy = Enemy(self,"assets/Textures/Enemy_01.png", Vector2(500,200))
        self.enemy2 = Enemy(self,"assets/Textures/Enemy_01.png", Vector2(0,250))
        self.all_enemies.append(self.enemy)
        self.all_enemies.append(self.enemy2)

        self.enemy.add_rigidbody(self.physics, mass=5, shape_type="box")
        self.enemy2.add_rigidbody(self.physics, mass=5, shape_type="box")

        self.add_entity(self.enemy)
        self.add_entity(self.enemy2)
        self.add_entity(self.player)

    def update(self):
        super().update()
        #self.resolve_collision_same_group(self.all_enemies)


    def draw(self):
        super().draw()

