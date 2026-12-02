import pygame
import os

from settings import (
    ASSET_DIRECTORY,
    PLAYER_COLOR,
    ENEMY_COLOR,
    COIN_COLOR,
    GAME_WIDTH,
    GAME_HEIGHT,
    SKY,
    GROUND,
    PLATFORM,
)

# ============================================================
# ASSET LOADING
# ============================================================

def load_image(filename, fallback_size, fallback_color):
    """
    Loads an image from the assets folder.

    If the image does not exist, it creates a placeholder image.
    """

    path = os.path.join(
        ASSET_DIRECTORY,
        filename
    )

    if os.path.exists(path):

        try:

            image = pygame.image.load(path).convert_alpha()

            return image

        except pygame.error:

            print(f"Could not load image: {path}")

    # Create fallback image
    image = pygame.Surface(
        fallback_size,
        pygame.SRCALPHA
    )

    image.fill(fallback_color)

    return image

def load_assets():

    assets = {}

    # ==========================================
    # PLAYER
    # ==========================================

    # IDLE ANIMATION - 8 FRAMES

    for i in range(1, 9):

        assets[f"player_idle_{i}"] = load_image(
            f"player_idle_{i}.png",
            (32, 48),
            PLAYER_COLOR
        )

    # PLAYER WALK - 7 FRAMES

    for i in range(1, 8):

        assets[f"player_walk_{i}"] = load_image(
            f"player_walk_{i}.png",
            (32, 48),
            PLAYER_COLOR
        )

    # PLAYER RUN - 8 FRAMES

    for i in range(1, 9):

        assets[f"player_run_{i}"] = load_image(
            f"player_run_{i}.png",
            (32, 48),
            PLAYER_COLOR
        )

    # PLAYER JUMP - 8 FRAMES

    for i in range(1, 9):

        assets[f"player_jump_{i}"] = load_image(
            f"player_jump_{i}.png",
            (32, 48),
            PLAYER_COLOR
        )

    assets["player_fall"] = load_image(
        "player_fall.png",
        (32, 48),
        PLAYER_COLOR
    )


    # ==========================================
    # PLAYER - Light
    # ==========================================

    for i in range(1, 9):

        assets[f"player_idle_light_{i}"] = load_image(
            f"player_idle_light_{i}.png",
            (32, 48),
            PLAYER_COLOR
    )

    for i in range(1, 9):

        assets[f"player_run_light_{i}"] = load_image(
            f"player_run_light_{i}.png",
            (32, 48),
            PLAYER_COLOR
        )
        
    for i in range(1, 8):

        assets[f"player_walk_light_{i}"] = load_image(
            f"player_walk_light_{i}.png",
            (32, 48),
            PLAYER_COLOR
        )

    for i in range(1, 9):

        assets[f"player_jump_light_{i}"] = load_image(
            f"player_jump_light_{i}.png",
            (32, 48),
            PLAYER_COLOR
        )

    assets["player_fall_lantern"] = load_image(
        "player_fall_lantern.png",
        (32, 48),
        PLAYER_COLOR
    )

    # ==========================================
    # PLAYER - ATTACK
    # ==========================================

    for i in range(1, 8):

        assets[f"player_attack_{i}"] = load_image(
            f"player_attack_{i}.png",
            (32, 48),
            PLAYER_COLOR
        )

    for i in range(1, 8):

        assets[f"player_attack_light_{i}"] = load_image(
            f"player_attack_light_{i}.png",
            (32, 48),
            PLAYER_COLOR
        )

    # ==========================================
    # OTHER ASSETS
    # ==========================================

    assets["enemy"] = load_image(
        "enemy.png",
        (24, 24),
        ENEMY_COLOR
    )

    assets["coin"] = load_image(
        "coin.png",
        (12, 12),
        COIN_COLOR
    )

    assets["background"] = load_image(
        "background.png",
        (GAME_WIDTH, GAME_HEIGHT),
        SKY
    )

    assets["ground"] = load_image(
        "ground.png",
        (16, 16),
        GROUND
    )

    assets["platform"] = load_image(
        "platform.png",
        (16, 16),
        PLATFORM
    )

    return assets