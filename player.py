import pygame

from settings import (
    WALK_SPEED,
    RUN_SPEED,
    GRAVITY,
    MAX_FALL_SPEED,
    WORLD_WIDTH
)

# ============================================================
# Player
# ============================================================

class Player(pygame.sprite.Sprite):

    def check_ground(self, platforms):

        self.on_ground = False

        # Move the collision box down by 1 pixel
        ground_check = self.rect.copy()

        ground_check.y += 1

        for platform in platforms:

            if ground_check.colliderect(platform.rect):

                self.on_ground = True

                if self.vel_y >= 0:

                    self.vel_y = 0

                break

    def __init__(self, x, y, assets, audio):

        super().__init__()

        #==========================================
        # LANTERN
        #==========================================

        self.lantern_on = False

        # ==========================================
        # PLAYER SPRITE SIZE
        # ==========================================

        self.sprite_width = 96
        self.sprite_height = 144

        # ==========================================
        # LOAD ANIMATIONS
        # ==========================================

        self.animations = {
        "normal": {
            "idle": [],
            "walk": [],
            "run": [],
            "jump": [],
            "fall": [],
            "attack": []
        },

        "lantern": {
            "idle": [],
            "walk": [],
            "run": [],
            "jump": [],
            "fall": [],
            "attack": []
        }
        }

        # ------------------------------------------
        # ATTACK ANIMATIONS
        # ------------------------------------------

        self.animations["normal"]["attack"] = [
            pygame.transform.scale(
                assets[f"player_attack_{i}"],
                (self.sprite_width, self.sprite_height)
            )
            for i in range(1, 8)
        ]

        self.animations["lantern"]["attack"] = [
            pygame.transform.scale(
                assets[f"player_attack_light_{i}"],
                (self.sprite_width, self.sprite_height)
            )
            for i in range(1, 8)
        ]

        # ------------------------------------------
        # NORMAL ANIMATIONS
        # ------------------------------------------

        # IDLE - 8 FRAMES

        self.animations["normal"]["idle"] = [
            pygame.transform.scale(
                assets[f"player_idle_{i}"],
                (self.sprite_width, self.sprite_height)
            )
            for i in range(1, 9)
        ]

        # WALK - 7 FRAMES

        self.animations["normal"]["walk"] = [
            pygame.transform.scale(
                assets[f"player_walk_{i}"],
                (self.sprite_width, self.sprite_height)
            )
            for i in range(1, 8)
        ]

        # RUN - 8 FRAMES

        self.animations["normal"]["run"] = [
            pygame.transform.scale(
                assets[f"player_run_{i}"],
                (self.sprite_width, self.sprite_height)
            )
            for i in range(1, 9)
        ]

        # JUMP - 8 FRAMES

        self.animations["normal"]["jump"] = [
            pygame.transform.scale(
                assets[f"player_jump_{i}"],
                (self.sprite_width, self.sprite_height)
            )
            for i in range(1, 9)
        ]

        # FALL - 1 FRAME

        self.animations["normal"]["fall"] = [
            pygame.transform.scale(
                assets["player_fall"],
                (self.sprite_width, self.sprite_height)
            )
        ]
        # ------------------------------------------
        # LANTERN ANIMATIONS
        # ------------------------------------------

        self.animations["lantern"]["idle"] = [
            pygame.transform.scale(
                assets[f"player_idle_light_{i}"],
                (self.sprite_width, self.sprite_height)
            )
            for i in range(1, 9)
        ]

        self.animations["lantern"]["walk"] = [
            pygame.transform.scale(
                assets[f"player_walk_light_{i}"],
                (self.sprite_width, self.sprite_height)
            )
            for i in range(1, 8)
        ]

        self.animations["lantern"]["run"] = [
            pygame.transform.scale(
                assets[f"player_run_light_{i}"],
                (self.sprite_width, self.sprite_height)
            )
            for i in range(1, 9)
        ]

        self.animations["lantern"]["jump"] = [
            pygame.transform.scale(
                assets[f"player_jump_light_{i}"],
                (self.sprite_width, self.sprite_height)
            )
            for i in range(1, 9)
        ]

        self.animations["lantern"]["fall"] = [
            pygame.transform.scale(assets["player_fall_lantern"], (self.sprite_width, self.sprite_height))
        ]

        # ==========================================
        # ANIMATION SETTINGS
        # ==========================================

        self.current_animation = "idle"

        self.is_attacking = False
        self.attack_animation_finished = False

        self.jump_animation_finished = False

        self.frame_index = 0

        self.jump_animation_speed = 90
        self.animation_speed = 120
        self.attack_animation_speed = 180
        self.walk_animation_speed = 180
        self.run_animation_speed = 100
        self.last_animation_time = pygame.time.get_ticks()

        # ==========================================
        # DIRECTION
        # ==========================================

        # 1 = facing right
        # -1 = facing left

        self.facing = 1

        # ==========================================
        # INITIAL IMAGE
        # ==========================================

        # Visible sprite

        self.image = self.animations["normal"]["idle"][0]

        self.rect = self.image.get_rect(
            topleft=(x, y)
        )

        # Actual collision box (slightly smaller than the sprite)

        self.rect = pygame.Rect(
            self.rect.x + 4,
            self.rect.y + 4,
            self.rect.width - 8,
            self.rect.height - 4
        )

        # Visible sprite position
        self.draw_rect = self.image.get_rect(
            midbottom=self.rect.midbottom
        )

        # ==========================================
        # PHYSICS
        # ==========================================

        self.vel_x = 0

        self.vel_y = 0

        self.on_ground = False

        self.lives = 3

        self.score = 0

        self.invulnerable = 0

        self.audio = audio

    # ==============================================
    # LANTERN
    # ==============================================

    def toggle_lantern(self):

        self.lantern_on = not self.lantern_on

    def set_animation(self, animation):

        if self.current_animation != animation:

            self.current_animation = animation
            self.frame_index = 0

            self.last_animation_time = pygame.time.get_ticks()

    # ==============================================
    # UPDATE
    # ==============================================

    def update(self, platforms):

        keys = pygame.key.get_pressed()

        self.vel_x = 0

        walking = keys[pygame.K_LCTRL] or keys[pygame.K_RCTRL]

        self.movement_speed = (
            WALK_SPEED if walking else RUN_SPEED
        )

        # ==========================================
        # MOVEMENT
        # ==========================================

        if not self.is_attacking:

            if keys[pygame.K_LEFT] or keys[pygame.K_a]:

                self.vel_x = -self.movement_speed

                self.facing = -1

            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:

                self.vel_x = self.movement_speed

                self.facing = 1

        # ==========================================
        # GRAVITY
        # ==========================================

        self.vel_y += GRAVITY

        if self.vel_y > MAX_FALL_SPEED:

            self.vel_y = MAX_FALL_SPEED

        # ==========================================
        # HORIZONTAL MOVEMENT
        # ==========================================

        self.rect.x += self.vel_x

        self.collide_horizontal(platforms)

        print(
            "Player X:", self.rect.x,
            "| Velocity:", self.vel_x,
            "| World width:", 2000
        )

        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(self.rect.right, WORLD_WIDTH)

        # ==========================================
        # VERTICAL MOVEMENT
        # ==========================================

        self.rect.y += self.vel_y

        self.on_ground = False

        self.collide_vertical(platforms)

        self.check_ground(platforms)

        # ==========================================
        # SELECT ANIMATION
        # ==========================================

        if self.is_attacking:

            self.set_animation("attack")

        elif not self.on_ground:

            if not self.jump_animation_finished:
                self.set_animation("jump")

            elif self.vel_y > 0:
                self.set_animation("fall")

        else:

            if self.vel_x != 0:

                if walking:
                    self.set_animation("walk")

                else:
                    self.set_animation("run")

            else:
                self.set_animation("idle")

        # ==========================================
        # UPDATE ANIMATION FRAME
        # ==========================================

        self.animate()

        # ==========================================
        # INVULNERABILITY
        # ==========================================

        if self.invulnerable > 0:

            self.invulnerable -= 1

    # ==============================================
    # ANIMATION
    # ==============================================

    
    def animate(self):

        current_animations = (
            self.animations["lantern"]
            if self.lantern_on
            else self.animations["normal"]
        )

        frames = current_animations[self.current_animation]

        if not frames:
            return

        current_time = pygame.time.get_ticks()

        if self.current_animation == "attack":

            animation_delay = self.attack_animation_speed

        elif self.current_animation == "walk":

            animation_delay = self.walk_animation_speed

        elif self.current_animation == "jump":

            animation_delay = self.jump_animation_speed

        elif self.current_animation == "run":

            animation_delay = self.run_animation_speed

        else:

            animation_delay = self.animation_speed

        if current_time - self.last_animation_time >= animation_delay:

            self.last_animation_time = current_time

            # ATTACK ANIMATION
            if self.current_animation == "attack":

                if self.frame_index < len(frames) - 1:

                    self.frame_index += 1

                else:

                    self.attack_animation_finished = True

            # NORMAL ANIMATIONS
            elif self.current_animation == "jump":
                if self.frame_index < len(frames) - 1:
                    self.frame_index += 1
                else:
                    self.jump_animation_finished = True

            else:
                self.frame_index += 1
                self.frame_index %= len(frames)

        self.frame_index = min(
            self.frame_index,
            len(frames) - 1
        )

        if self.current_animation == "jump":
            print("Jump frame:", self.frame_index + 1)

        if self.current_animation == "jump":
        
            print(
            "Frame:", self.frame_index + 1,
            "| Velocity:", self.vel_y,
            "| On ground:", self.on_ground
        )

        if self.on_ground:
            self.jump_animation_finished = False

        original_image = frames[self.frame_index]

        if self.facing == -1:

            self.image = pygame.transform.flip(
                original_image,
                True,
                False
            )

        else:

            self.image = original_image

        # Keep the sprite aligned with the collision box
        self.draw_rect = self.image.get_rect(
            midbottom=self.rect.midbottom
        )


    # ==============================================
    # COLLISION
    # ==============================================

    def collide_horizontal(self, platforms):

        for platform in platforms:

            if platform.is_ground:
                continue

            if self.rect.colliderect(platform.rect):

                if self.vel_x > 0:

                    self.rect.right = platform.rect.left

                elif self.vel_x < 0:

                    self.rect.left = platform.rect.right

    # ==============================================
    # VERTICAL COLLISION
    # ==============================================

    def collide_vertical(self, platforms):

        for platform in platforms:

            if self.rect.colliderect(platform.rect):

                if self.vel_y > 0:

                    self.rect.bottom = platform.rect.top

                    self.vel_y = 0

                    self.on_ground = True

                elif self.vel_y < 0:

                    self.rect.top = platform.rect.bottom

                    self.vel_y = 0

    # ==============================================
    # RESPAWN
    # ==============================================

    def respawn(self, position):

        self.rect.topleft = position

        self.vel_x = 0

        self.vel_y = 0

        self.invulnerable = 90