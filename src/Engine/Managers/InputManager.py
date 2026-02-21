import pygame.key

class InputManager:
    #def __init__(self):


    def Axis(self, direction):
        keys = pygame.key.get_pressed()
        if direction == "Horizontal":
            if keys[pygame.K_a] or keys[pygame.K_LEFT]:
                return -1
            if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                return 1
        if direction == "Vertical":
            if keys[pygame.K_w] or keys[pygame.K_UP]:
                return -1
            if keys[pygame.K_s] or keys[pygame.K_DOWN]:
                return 1

        return 0



