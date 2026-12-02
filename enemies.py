
import pygame

class Enemy(pygame.sprite.Sprite):

    def __init__(
        self,
        x,
        y,
        patrol_distance=60,
        assets=None
    ):

        super().__init__()

        # Load original sprite
        self.original_image = pygame.transform.scale(
            assets["enemy"],
            (24, 24)
        )

        self.image = self.original_image

        self.rect = self.image.get_rect(
            topleft=(x, y)
        )

        # Patrol settings
        self.start_x = x

        self.patrol_distance = patrol_distance

        self.speed = 1

        # 1 = facing right
        # -1 = facing left
        self.direction = 1

        # Health
        self.max_health = 3
        self.health = self.max_health

    def take_damage(self, damage):

        self.health -= damage

        if self.health <= 0:
            self.kill()

    def update(self):

        # Move enemy
        self.rect.x += (
            self.speed * self.direction
        )

        # Check right boundary
        if self.rect.x > (
            self.start_x + self.patrol_distance
        ):

            self.direction = -1

        # Check left boundary
        elif self.rect.x < self.start_x:

            self.direction = 1

        # Flip sprite
        if self.direction == -1:

            self.image = pygame.transform.flip(
                self.original_image,
                True,
                False
            )

        else:

            self.image = self.original_image
