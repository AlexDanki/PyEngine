from src.Engine.Core.MonoBehavior import MonoBehavior

class PlayerMove(MonoBehavior):
    def __init__(self, game_object):
        super().__init__(game_object)
        self.speed = 300

    def update(self):
        super().update()
        self.move()

    def move(self):
        h = self.engine.context.input.Axis("Horizontal")
        v = self.engine.context.input.Axis("Vertical")

        target_diretion = self.Vector2(h, v)

        if target_diretion.magnitude() > 0:
            self.gameObject.pos += target_diretion.normalize() * self.speed * self.deltaTime

