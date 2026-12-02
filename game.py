import pygame

from settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    GAME_WIDTH,
    GAME_HEIGHT,
    FPS,
    FULLSCREEN,
    WORLD_WIDTH,
    WORLD_HEIGHT,
    JUMP_STRENGTH,
)

from lighting import LightingSystem
import player
from camera import Camera
from audio import load_audio, play_sound, set_sfx_volume
from player import Player
from assets import load_assets
from levels import build_level
from combat import CombatSystem
from menu import MainMenu

from ui import (
    draw_hud,
    game_over_screen,
    level_complete_screen
)

from settings_menu import SettingsMenu

from cutscenes import OpeningCutscene

# ============================================================
# GAME CLASS
# ============================================================

class Game:

    def __init__(self):

        # ----------------------------------------------------
        # INITIALIZE PYGAME
        # ----------------------------------------------------

        pygame.init()

        pygame.mixer.init(
            frequency=44100,
            size=-16,
            channels=2,
            buffer=512
        )

        # ----------------------------------------------------
        # DISPLAY
        # ----------------------------------------------------

        if FULLSCREEN:

            self.screen = pygame.display.set_mode(
                (SCREEN_WIDTH, SCREEN_HEIGHT),
                pygame.FULLSCREEN
            )

        else:

            self.screen = pygame.display.set_mode(
                (SCREEN_WIDTH, SCREEN_HEIGHT)
            )

        pygame.display.set_caption("Pixel Platformer")

        # ----------------------------------------------------
        # GAME SURFACE
        # ----------------------------------------------------

        self.game_surface = pygame.Surface(
            (GAME_WIDTH, GAME_HEIGHT)
        )

        # ----------------------------------------------------
        # CLOCK
        # ----------------------------------------------------

        self.clock = pygame.time.Clock()

        # ----------------------------------------------------
        # FONTS
        # ----------------------------------------------------

        self.font = pygame.font.SysFont(
            "Arial",
            12,
            bold=True
        )

        self.large_font = pygame.font.SysFont(
            "Arial",
            32,
            bold=True
        )

        # ----------------------------------------------------
        # ASSETS AND AUDIO
        # ----------------------------------------------------

        self.assets = load_assets()

        self.audio = load_audio()

        self.lighting = LightingSystem()

        # ----------------------------------------------------
        # BACKGROUND MUSIC
        # ----------------------------------------------------

        if self.audio["music"] is not None:

            pygame.mixer.music.load(
                self.audio["music"]
            )

            pygame.mixer.music.set_volume(0.30)

            pygame.mixer.music.play(-1)

        # ----------------------------------------------------
        # GAME STATE
        # ----------------------------------------------------

        self.running = True
        self.state = "main_menu"

        self.previous_state = "main_menu"

        self.main_menu = MainMenu()

        self.settings_menu = SettingsMenu()

        # CUTSCENE
        self.cutscene = OpeningCutscene(
            GAME_WIDTH,
            GAME_HEIGHT
        )

        self.apply_audio_settings()

        self.reset_level()

    # ========================================================
    # RESET LEVEL
    # ========================================================

    def reset_level(self):

        (
            self.platforms,
            self.enemies,
            self.coins,
            self.player_start
        ) = build_level(self.assets)

        self.player = Player(
            *self.player_start,
            self.assets,
            self.audio
        )

        self.camera = Camera(
            WORLD_WIDTH,
            WORLD_HEIGHT
        )

        self.combat = CombatSystem()

        self.lighting.set_ambient_light(80)

    # ========================================================
    # HANDLE EVENTS
    # ========================================================

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            # MAIN MENU INPUT

            if self.state == "main_menu":

                mouse_pos = pygame.mouse.get_pos()

                mouse_pos = (
                    int(mouse_pos[0] * GAME_WIDTH / SCREEN_WIDTH),
                    int(mouse_pos[1] * GAME_HEIGHT / SCREEN_HEIGHT)
                )

                action = self.main_menu.handle_event(
                    event,
                    mouse_pos
                )

                if action == "START GAME":

                    self.state = "playing"

                elif action == "SETTINGS":

                    self.previous_state = "main_menu"

                    self.state = "settings"

                elif action == "EXTRAS":

                    self.state = "extras"

                elif action == "QUIT GAME":

                    self.running = False

            # ESCAPE TO OPEN/CLOSE SETTINGS

            if (
                event.type == pygame.KEYDOWN
                and event.key == pygame.K_ESCAPE
            ):

                if self.state == "playing":
                    self.state = "settings"

                elif self.state == "settings":
                    self.state = "playing"

                elif self.state in (
                    "extras",
                    "save_slots"
                ):
                    self.state = "main_menu"

            # LANTERN TOGGLE

            if (
                event.type == pygame.KEYDOWN
                and event.key == pygame.K_f
                and self.state == "playing"
            ):
                self.player.toggle_lantern()

            # JUMP
            if (
                event.type == pygame.KEYDOWN
                and event.key in (
                    pygame.K_SPACE,
                    pygame.K_UP,
                    pygame.K_w
                )
                and self.state == "playing"
                and self.cutscene.finished
            ):
                if self.player.on_ground:
                    self.player.vel_y = JUMP_STRENGTH
                    self.player.on_ground = False

                    self.player.jump_animation_finished = False

                    play_sound(
                        self.audio,
                        "jump"
                    )

            # ATTACK
            if self.state == "playing":

                if (
                    event.type == pygame.KEYDOWN
                    and event.key == pygame.K_j
                ):
                    self.combat.start_attack(self.player)

                if (
                    event.type == pygame.MOUSEBUTTONDOWN
                    and event.button == 1
                ):
                    self.combat.start_attack(self.player)

            # SETTINGS MENU INPUT
            if self.state == "settings":

                mouse_pos = pygame.mouse.get_pos()

                mouse_pos = (
                    int(mouse_pos[0] * GAME_WIDTH / SCREEN_WIDTH),
                    int(mouse_pos[1] * GAME_HEIGHT / SCREEN_HEIGHT)
                )

                action = self.settings_menu.handle_event(
                    event,
                    mouse_pos
                )

                if action == "resume":
                    self.state = self.previous_state

                elif action == "quit":
                    self.running = False

    # ========================================================
    # UPDATE
    # ========================================================

    def update(self, dt):

        # ----------------------------------------------------
        # CUTSCENE
        # ----------------------------------------------------

        if not self.cutscene.finished:

            self.cutscene.update()

            return True

        # ----------------------------------------------------
        # UPDATE OBJECTS
        # ----------------------------------------------------

        self.player.update(self.platforms)

        self.combat.update(dt, self.player)

        self.combat.create_hitbox(self.player)

        self.combat.check_enemy_hits(self.enemies)

        self.enemies.update()

        self.camera.update(self.player)

        print(
        "Player World X:", self.player.rect.x,
        "| Camera Offset:", self.camera.offset_x,
        "| Player Screen X:", self.camera.apply(self.player.rect).x
        )

        # ----------------------------------------------------
        # ENEMY COLLISION
        # ----------------------------------------------------

        if (
            pygame.sprite.spritecollideany(
                self.player,
                self.enemies
            )
            and self.player.invulnerable == 0
        ):

            self.player.lives -= 1

            play_sound(
                self.audio,
                "damage"
            )

            self.player.respawn(
                self.player_start
            )

        # ----------------------------------------------------
        # FALLING OFF MAP
        # ----------------------------------------------------

        if self.player.rect.top > GAME_HEIGHT:

            print(
                "PLAYER FELL!",
                "X:", self.player.rect.x,
                "Y", self.player.rect.y,
                "CAMERA:", self.camera.offset_x
            )

            self.player.lives -= 1

            play_sound(
                self.audio,
                "damage"
            )

            self.player.respawn(
                self.player_start
            )

        # ----------------------------------------------------
        # GAME OVER
        # ----------------------------------------------------

        if self.player.lives <= 0:

            game_over_screen(
                self.screen,
                self.game_surface,
                self.player,
                self.large_font,
                self.font,
                self.audio
            )

            play_sound(
                self.audio,
                "death"
            )

            self.reset_level()

            return False

        return True
    # ========================================================
    # DRAW
    # ========================================================

    def draw(self):

        # ----------------------------------------------------
        # BACKGROUND
        # ----------------------------------------------------

        background = self.assets["background"]

        background_width = background.get_width()

        # Calculate the first tile's position
        start_x = -(self.camera.offset_x % background_width)

        # Draw enough tiles to cover the screen
        for x in range(start_x, GAME_WIDTH, background_width):

            self.game_surface.blit(
                background,
                (x, -self.camera.offset_y)
            )

        # ----------------------------------------------------
        # PLATFORMS
        # ----------------------------------------------------

        for platform in self.platforms:

            self.game_surface.blit(
                platform.image,
                self.camera.apply(platform.rect)
            )

        # ----------------------------------------------------
        # COINS
        # ----------------------------------------------------

        for coin in self.coins:

            self.game_surface.blit(
                coin.image,
                self.camera.apply(coin.rect)
            )

        # ----------------------------------------------------
        # ENEMIES
        # ----------------------------------------------------

        for enemy in self.enemies:

            self.game_surface.blit(
                enemy.image,
                self.camera.apply(enemy.rect)
            )

        # ----------------------------------------------------
        # PLAYER
        # ----------------------------------------------------

        self.game_surface.blit(
            self.player.image,
            self.camera.apply(self.player.draw_rect)
        )

        self.combat.draw_debug(
            self.game_surface, 
            self.camera
        )

        # ----------------------------------------------------
        # LIGHTING
        # ----------------------------------------------------

        self.lighting.draw(
            self.game_surface,
            self.player,
            self.camera
        )

        # ----------------------------------------------------
        # HUD
        # ----------------------------------------------------

        draw_hud(
            self.game_surface,
            self.player,
            self.font,
            self.coins
        )

        # ----------------------------------------------------
        # CUTSCENE
        # ----------------------------------------------------

        if not self.cutscene.finished:

            self.cutscene.draw(
                self.game_surface
            )

        # ----------------------------------------------------
        # SETTINGS MENU
        # ----------------------------------------------------
        
        if self.state == "settings":
        
            self.settings_menu.draw(
                self.game_surface
            )
        
        # ----------------------------------------------------
        # SCALE TO FULL HD
        # ----------------------------------------------------

        pygame.transform.scale(
            self.game_surface,
            (SCREEN_WIDTH, SCREEN_HEIGHT),
            self.screen
        )

        pygame.display.flip()

    def apply_audio_settings(self):

        # BACKGROUND MUSIC
        pygame.mixer.music.set_volume(
            self.settings_menu.music_volume
        )

        # SOUND EFFECTS
        set_sfx_volume(
            self.audio,
            self.settings_menu.sfx_volume
        )

    # ========================================================
    # RUN GAME
    # ========================================================

    def run(self):

        while self.running:

            dt = self.clock.tick(FPS) / 1000

            self.handle_events()

            self.apply_audio_settings()

            if not self.running:
                break

            if self.state == "playing":

                self.update(dt)

            elif self.state == "main_menu":

                self.main_menu.update(dt)

            self.draw()

        pygame.quit()