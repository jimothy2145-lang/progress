
import pygame

from settings import GAME_WIDTH, GAME_HEIGHT


class LightingSystem:

    def __init__(self):

        self.radius = 140
        self.darkness = 220

        self.overlay = pygame.Surface(
            (GAME_WIDTH, GAME_HEIGHT),
            pygame.SRCALPHA
        )

    def set_ambient_light(self, darkness):
        self.darkness = darkness

    # ==============================================
    # DRAW LIGHTING
    # ==============================================

    def draw(self, screen, player, camera):

        # Apply environmental darkness
        self.overlay.fill(
            (0, 0, 0, self.darkness)
        )

        # Only illuminate player when lantern is on
        if player.lantern_on:

            player_screen = camera.apply(player.rect)
            light_center = player_screen.center

            steps = 30

            for i in range(steps, 0, -1):

                radius = int(
                    self.radius * i / steps
                )

                alpha = int(
                    self.darkness * (i / steps) ** 1.5
                )

                pygame.draw.circle(
                    self.overlay,
                    (0, 0, 0, alpha),
                    light_center,
                    radius
                )

        # Apply lighting overlay
        screen.blit(
            self.overlay,
            (0, 0)
        )
