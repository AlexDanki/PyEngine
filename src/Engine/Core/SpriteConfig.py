import pygame
class SpriteConfig(pygame.sprite.Sprite):
    def __init__(self, path, _owner, w ,h):
        super().__init__()
        self.pos = _owner.pos

        imagem_original = pygame.image.load(path).convert_alpha()
        self.image = pygame.transform.scale(imagem_original, (w, h))
        self.rect = self.image.get_rect()
        self.rect.center = (self.pos.x, self.pos.y)
        self.owner = _owner