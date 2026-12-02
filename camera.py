from settings import (
    GAME_WIDTH,
    GAME_HEIGHT,
)

# ============================================================
# CAMERA
# ============================================================

class Camera:

    def __init__(self, world_width, world_height):

        self.offset_x = 0
        self.offset_y = 0

        self.world_width = world_width
        self.world_height = world_height

    def update(self, player):

        # Center the camera on the player
        self.offset_x = player.rect.centerx - GAME_WIDTH // 2
        self.offset_y = player.rect.centery - GAME_HEIGHT // 2

        # Prevent camera from going beyond world boundaries
        self.offset_x = max(
            0,
            min(
                self.offset_x,
                self.world_width - GAME_WIDTH
            )
        )

        self.offset_y = max(
            0,
            min(
                self.offset_y,
                self.world_height - GAME_HEIGHT
            )
        )

    def apply(self, rect):

        return rect.move(
            -self.offset_x,
            -self.offset_y
        )