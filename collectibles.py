import pygame


class Coin(pygame.sprite.Sprite):

    def __init__(self, x, y, assets):

        super().__init__()

        self.image = pygame.transform.scale(
            assets["coin"],
            (12, 12)
        )

        self.rect = self.image.get_rect(
            topleft=(x, y)
        )
