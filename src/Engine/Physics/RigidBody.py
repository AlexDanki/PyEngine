import pymunk
import pygame

class RigidBody:
    def __init__(self, game_object, physics_engine, mass=1, shape_type="circle", size=50):
        self.game_object = game_object
        self.physics_engine = physics_engine

        moment = pymunk.moment_for_circle(mass, 0, size//2) if shape_type == "circle" else pymunk.moment_for_box(mass, (size, size))
        self.body = pymunk.Body(mass, moment)
        self.body.position = (game_object.pos.x, game_object.pos.y)

        if shape_type == "circle":
            self.shape = pymunk.Circle(self.body, size//2)
        elif shape_type == "box":
            self.shape = pymunk.Poly.create_box(self.body, (size, size))

        physics_engine.add_body(self.body, self.shape)

        # por padrão, usa a função de velocidade normal
        self.body.velocity_func = pymunk.Body.update_velocity

    def sync(self):
        self.game_object.pos = pygame.math.Vector2(self.body.position)
        self.game_object.sprite.rect.center = self.game_object.pos

    def set_gravity_enabled(self, enabled: bool):
        if enabled:
            # volta a usar a função padrão (gravidade global do space)
            self.body.velocity_func = pymunk.Body.update_velocity
        else:
            # ignora gravidade, mas mantém damping
            def ignore_gravity(body, gravity, damping, dt):
                pymunk.Body.update_velocity(body, (0,0), damping, dt)
            self.body.velocity_func = ignore_gravity
