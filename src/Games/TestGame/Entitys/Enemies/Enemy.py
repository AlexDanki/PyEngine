from asyncio.windows_events import NULL

#from main import game
from src.Engine.Core.GameObject import GameObject
from src.Engine.Physics.Physics import  check_spheres_collision


class Enemy(GameObject):
    def __init__(self, _game, pos, path, w = 50, h = 50):
        super().__init__(path, pos, w, h)
        self.game = _game
        self.speed = 50
        self.enable_gravity(False)
        self.radius = 15

    def update(self):
        super().update()
        self.purchase()
        self.check_collision_with_player()

    def purchase(self):
        direction = (self.game.player.pos - self.gameObject.pos)
        directionNormalized = self.Vector2(direction).normalize()

        # movimento normal
        distance = self.Vector2(direction).length()
        self.rigidbody.body.velocity = tuple(directionNormalized * self.speed)

    def gizmos_circle(self):
        super().gizmos_circle()
        self.can_draw_circle = True
        self.draw_circle_radius = self.radius
        self.draw_circle_color = (61, 252, 3, 100)

    def check_collision_with_player(self):
        collision = check_spheres_collision(self.gameObject.pos, self.game.player.pos, self.radius, self.game.player.radius)
        if collision:
            self.game.player.is_killed = True