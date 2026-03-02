import pymunk

class PhysicsEngine:
    def __init__(self):
        self.space = pymunk.Space()
        self.space.gravity = (0, 900)  # sem gravidade por padrão

    def step(self, delta_time):
        self.space.step(delta_time)

    def add_body(self, body, shape):
        self.space.add(body, shape)


    def remove_body(self, body, shape):
        self.space.remove(body, shape)
