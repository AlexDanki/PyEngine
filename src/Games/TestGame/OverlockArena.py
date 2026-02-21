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

    def inity_game(self):
        # Enemyes Initializing
        self.enemy = Enemy("assets/Textures/Enemy_01.png", Vector2(500,200))
        self.all_enemies.append(self.enemy)
        self.add_entity(self.enemy)

        #Player Initializing
        self.player = Player("assets/Textures/HexagomPlayer.png", Vector2(0, 0), self)
        self.add_entity(self.player)

    def update(self):
        super().update()
        print(self.all_entities)


    def draw(self):
        print("")

