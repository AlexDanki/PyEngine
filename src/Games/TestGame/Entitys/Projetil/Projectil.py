from src.Engine.Core.GameObject import GameObject

class Projectil(GameObject):
    def __init__(self, pos, path, w = 100, h = 100):
        super().__init__(path, pos, w, h)
        self.speed = 700
        self.direction = self.Vector2(0, 0)
        self.life_time = 4
        self.cur_life_time = 0
        self.is_death = False

    def update(self):
        super().update()
        self.destroy()
        self.move()

    def move(self):
        self.gameObject.pos += self.direction * self.speed * self.deltaTime

    def set_direction(self, direction):
        self.direction = direction

    def destroy(self):
        self.cur_life_time += self.deltaTime
        if self.cur_life_time >= self.life_time:
            self.kill()


