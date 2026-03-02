import pygame.key

class InputManager:
    #def __init__(self):

    def Axis(self, direction):
        if direction == "Horizontal":
            if self.key_pressed("A") or self.key_pressed("Left"):
                return -1
            if self.key_pressed("D") or self.key_pressed("Right"):
                return 1
        if direction == "Vertical":
            if self.key_pressed("W") or self.key_pressed("Up"):
                return -1
            if self.key_pressed("S") or self.key_pressed("Down"):
                return 1

        return 0

    def key_pressed(self, key):

        keys = pygame.key.get_pressed()

        # Directional Arrows
        if key == "Left" and keys[pygame.K_LEFT]:
            return True
        elif key == "Right" and keys[pygame.K_RIGHT]:
            return True
        elif key == "Up" and keys[pygame.K_UP]:
            return True
        elif key == "Down" and keys[pygame.K_DOWN]:
            return True

        # Directional Letter
        elif key == "A" and keys[pygame.K_a]:
            return True
        elif key == "D" and keys[pygame.K_d]:
            return True
        elif key == "W" and keys[pygame.K_w]:
            return True
        elif key == "S" and keys[pygame.K_s]:
            return True

        # Fire
        elif key == "Space" and keys[pygame.K_SPACE]:
            return True

        return False

    def mouse_pressed(self, key):
        if key == "Left" and pygame.mouse.get_pressed()[0]:
            return True
        if key == "Wheel" and pygame.mouse.get_pressed()[1]:
            return True
        if key == "Right" and pygame.mouse.get_pressed()[2]:
            return True

        return False



