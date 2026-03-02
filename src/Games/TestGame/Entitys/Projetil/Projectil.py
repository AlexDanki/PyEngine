from src.Engine.Core.GameObject import GameObject
from src.Engine.Physics.Physics import check_spheres_collision

class Projectil(GameObject):
    def __init__(self, _game, pos, path, w = 20, h = 20):
        super().__init__(path, pos, w, h)
        self.speed = 300 #700
        self.direction = self.Vector2(0, 0)
        self.life_time = 4
        self.cur_life_time = 0
        self.is_death = False
        self.game = _game

    def update(self):
        super().update()
        self.destroy()
        self.move()
        self.check_collision_with_enemy()

    def move(self):
        self.gameObject.pos += self.direction * self.speed * self.deltaTime

    def set_direction(self, direction):
        self.direction = direction

    def destroy(self):
        self.cur_life_time += self.deltaTime
        if self.cur_life_time >= self.life_time:
            self.kill()

    def check_collision_with_enemy(self):
        for enemy in self.game.all_enemies:
            collision = check_spheres_collision(self.gameObject.pos, enemy.gameObject.pos, 5, 15)
            if collision:
                self.gameObject.kill()

    def gizmos_circle(self):
        super().gizmos_circle()
        self.can_draw_circle = False
        self.draw_circle_radius = 10

