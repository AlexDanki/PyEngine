from asyncio.windows_events import NULL
from src.Games.TestGame.Entitys.Projetil.Projectil import Projectil

import pygame

from src.Engine.Core.MonoBehavior import MonoBehavior
class PlayerShoot(MonoBehavior):

    def __init__(self, game_object, _game):
        super().__init__(game_object)
        self.nearEnemy = NULL
        self.game = _game
        self.min_distance_to_shoot = 300
        self.fire_rate = 0.5
        self.fire_time = self.fire_rate

    def update(self):
        super().update()
        self.shoot()

    def shoot(self):
        self.check_near_enemy()

        self.fire_time += self.deltaTime

        if self.fire_time >= self.fire_rate:
            if self.nearEnemy:
                projectil = Projectil("assets/Textures/Projectil.png", self.gameObject.pos, 30, 30)
                direction = self.Vector2(self.nearEnemy.pos - self.gameObject.pos).normalize()
                projectil.set_direction(direction)
                self.game.add_entity(projectil)
                print("Atirando")
            self.fire_time = 0

    def check_near_enemy(self):
        lastDistance = 1000000
        for enemy in self.game.all_enemies:
            vector = pygame.math.Vector2(enemy.pos - self.gameObject.pos)
            distance = vector.magnitude()

            if distance < lastDistance:
                self.nearEnemy = enemy
                lastDistance = distance

            if distance > self.min_distance_to_shoot:
                self.nearEnemy = NULL