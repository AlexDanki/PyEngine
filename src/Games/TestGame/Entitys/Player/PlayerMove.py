from src.Engine.Core.MonoBehavior import MonoBehavior

class PlayerMove(MonoBehavior):
    def __init__(self, game_object):
        super().__init__(game_object)
        self.speed = 80
        self.target_direction = self.Vector2(0, 0)

    def update(self):
        super().update()
        self.move()

    def move(self):
        self.target_direction = self.Vector2(0, 0)

        h = self.engine.context.input.Axis("Horizontal")
        v = self.engine.context.input.Axis("Vertical")

        self.target_direction = self.Vector2(h, v)

        if self.target_direction.length() > 0:
            self.gameObject.pos += self.target_direction.normalize() * self.speed * self.deltaTime

