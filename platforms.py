
import pygame

def create_tiled_surface(source_image, width, height):
    tile_width = source_image.get_width()
    tile_height = source_image.get_height()

    surface = pygame.Surface((width, height), pygame.SRCALPHA)

    for x in range(0, width, tile_width):
        for y in range(0, height, tile_height):
            remaining_width = min(tile_width, width - x)
            remaining_height = min(tile_height, height - y)

            surface.blit(
                source_image,
                (x, y),
                pygame.Rect(0, 0, remaining_width, remaining_height)
            )

    return surface


class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, assets, is_ground=False):
        super().__init__()

        self.is_ground = is_ground

        source_image = assets["ground"] if is_ground else assets["platform"]

        self.image = create_tiled_surface(source_image, width, height)
        self.rect = self.image.get_rect(topleft=(x, y))
