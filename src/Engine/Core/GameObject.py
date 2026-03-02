from src.Engine.Core.SpriteConfig import SpriteConfig
from pygame.math import Vector2
from src.Engine.Core.MonoBehavior import MonoBehavior
from src.Engine.Physics.RigidBody import RigidBody

class GameObject(MonoBehavior):
    def __init__(self, _pos, path = "assets/Textures/DefaultTexture.png", w = 100, h = 100):
        super().__init__(self)
        self.pos = Vector2(_pos)
        self.sprite = SpriteConfig(path, self, w, h)
        self.name = "name"
        self.rigidbody = None
        self.radius = 100


    def update(self):
        super().update()
        self.sprite.rect.center = self.pos
        if self.rigidbody:
            self.rigidbody.sync()

    def kill(self):
        self.sprite.kill()

    def add_rigidbody(self,  physics_engine, mass=1, shape_type="circle", is_trigger = False, collision_type = 0):
        self.rigidbody = RigidBody(self, physics_engine, mass, shape_type, self.sprite.rect.width)
        if is_trigger:
            self.rigidbody.shape.sensor = True
            self.rigidbody.shape.collision_type = collision_type

    def enable_gravity(self, enabled: bool):
        if self.rigidbody:
            self.rigidbody.set_gravity_enabled(enabled)
