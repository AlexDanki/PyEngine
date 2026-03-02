import pygame

class TimeManager:
    def __init__(self):
        self.clock = pygame.time.Clock()
        self.deltaTime = 0

    def calculate_deltaTime(self):
        # tick(60) limita a 60 FPS e retorna o tempo em milissegundos
        self.deltaTime = self.clock.tick(120) / 1000.0
        if self.deltaTime > 0.03: self.deltaTime = 0.03
