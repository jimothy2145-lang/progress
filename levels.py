import pygame

from settings import GAME_HEIGHT, WORLD_WIDTH
from platforms import Platform

# ============================================================
# BUILD LEVEL — THE FORGOTTEN FOREST
# ============================================================

def build_level(assets):

    platforms = pygame.sprite.Group()
    enemies = pygame.sprite.Group()
    coins = pygame.sprite.Group()

    # ========================================================
    # GROUND
    # ========================================================

    ground_y = GAME_HEIGHT - 32
    ground_width = 400

    for x in range(0, WORLD_WIDTH, ground_width):

        width = min(ground_width, WORLD_WIDTH - x)

        platforms.add(
            Platform(
                x,
                ground_y,
                width,
                32,
                assets,
                is_ground = True
            )
        )

    # ========================================================
    # PLAYER START
    # ========================================================

    player_start = (
        40,
        GAME_HEIGHT - 32 - 144
    )

    return (
        platforms,
        enemies,
        coins,
        player_start
    )