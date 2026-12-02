
import pygame

import camera


class CombatSystem:

    def __init__(self):

        # Attack state
        self.attacking = False

        # Attack timing
        self.attack_duration = 0.35
        self.attack_cooldown = 0.5

        self.attack_timer = 0
        self.cooldown_timer = 0

        # Attack properties
        self.attack_damage = 1
        self.attack_range = 45

        # Attack hitbox
        self.attack_hitbox = pygame.Rect(0, 0, 0, 0)

        self.hit_enemies = set()

    # ==============================================
    # START ATTACK
    # ==============================================

    def start_attack(self, player):

        if self.cooldown_timer > 0:
            return

        if self.attacking:
            return

        self.attacking = True

        self.hit_enemies.clear()

        self.attack_timer = self.attack_duration

        self.cooldown_timer = self.attack_cooldown

        player.is_attacking = True
        player.attack_animation_finished = False

        player.set_animation("attack")

        player.frame_index = 0
        player.last_animation_time = pygame.time.get_ticks()

    # ==============================================
    # UPDATE
    # ==============================================

    def update(self, dt, player):

        if self.cooldown_timer > 0:
            self.cooldown_timer -= dt

        if self.attacking:

            if player.attack_animation_finished:

                self.attacking = False
                player.is_attacking = False

    # ==============================================
    # CREATE ATTACK HITBOX
    # ==============================================

    def create_hitbox(self, player):

        if not self.attacking:
            self.attack_hitbox.width = 0
            self.attack_hitbox.height = 0
            return

        hitbox_width = 50
        hitbox_height = 75

        # Move the hitbox slightly down
        hitbox_y = player.rect.centery - 5

        # Let it overlap the player's collision box slightly
        overlap = 35

        if player.facing == 1:
            hitbox_x = player.rect.right - overlap
        else:
            hitbox_x = player.rect.left - hitbox_width + overlap

        self.attack_hitbox = pygame.Rect(
            hitbox_x,
            hitbox_y,
            hitbox_width,
            hitbox_height
        )

    def check_enemy_hits(self, enemies):

        if not self.attacking:
            return

        for enemy in enemies:

            if enemy in self.hit_enemies:
                continue

            if self.attack_hitbox.colliderect(enemy.rect):

                enemy.take_damage(self.attack_damage)
                self.hit_enemies.add(enemy)

    def draw_debug(self, screen, camera):

        if not self.attacking:
            return

        hitbox_screen = camera.apply(
            self.attack_hitbox
        )

        pygame.draw.rect(
            screen,
            (255, 0, 0),
            hitbox_screen,
            1
        )