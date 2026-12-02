import pygame
import json
import os

from settings import (
    GAME_WIDTH,
    GAME_HEIGHT,
    WHITE,
    BLACK
)

# ============================================================
# SETTINGS MENU
# ============================================================

class SettingsMenu:

    def __init__(self):

        self.active = False

        # ----------------------------------------------------
        # FONTS
        # ----------------------------------------------------

        self.title_font = pygame.font.SysFont(
            "Arial",
            32,
            bold=True
        )

        self.font = pygame.font.SysFont(
            "Arial",
            18
        )

        # ----------------------------------------------------
        # MENU COLOURS
        # ----------------------------------------------------

        self.background_color = (25, 25, 30)
        self.panel_color = (38, 38, 45)
        self.highlight_color = (90, 160, 220)
        self.text_color = (235, 235, 240)

        #----------------------------------------------------
        # SETTINGS FILE
        #----------------------------------------------------

        self.settings_file = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "settings.json"
        )

        # ----------------------------------------------------
        # AUDIO SETTINGS
        # ----------------------------------------------------

        self.music_volume = 0.3
        self.sfx_volume = 1.0
        self.load_settings()

        # AUDIO SLIDERS

        self.music_slider = pygame.Rect(
            195, 135, 230, 8
        )

        self.sfx_slider = pygame.Rect(
            195, 208, 230, 8
        )

        self.slider_width = 230
        self.slider_height = 8

        self.dragging_slider = None

        # BUTTONS

        self.resume_button = pygame.Rect(
            GAME_WIDTH // 2 - 185,
            285,
            170,
            42
        )

        self.quit_button = pygame.Rect(
            GAME_WIDTH // 2 + 15,
            285,
            170,
            42
        )

    # ========================================================
    # DRAW MENU
    # ========================================================

    
    
    def draw(self, surface):

        # ----------------------------------------------------
        # COLOUR PALETTE
        # ----------------------------------------------------

        navy = (7, 15, 29)
        panel = (14, 28, 44)
        panel_inner = (19, 39, 55)

        gold = (170, 151, 105)
        pale_gold = (213, 194, 148)

        teal = (65, 143, 157)
        dark_teal = (24, 61, 76)

        white = (220, 225, 220)
        muted = (139, 164, 169)

        red = (105, 43, 51)
        bright_red = (160, 70, 76)

        # ----------------------------------------------------
        # DARKEN GAME
        # ----------------------------------------------------

        overlay = pygame.Surface(
            (GAME_WIDTH, GAME_HEIGHT),
            pygame.SRCALPHA
        )

        overlay.fill((2, 7, 17, 195))
        surface.blit(overlay, (0, 0))

        # ----------------------------------------------------
        # MAIN PANEL
        # ----------------------------------------------------

        panel_rect = pygame.Rect(70, 12, 500, 336)

        pygame.draw.rect(
            surface, navy, panel_rect
        )

        pygame.draw.rect(
            surface, gold, panel_rect, 2
        )

        inner = panel_rect.inflate(-10, -10)

        pygame.draw.rect(
            surface, panel, inner
        )

        pygame.draw.rect(
            surface, (49, 76, 86), inner, 1
        )

        # ----------------------------------------------------
        # DECORATIVE CORNERS
        # ----------------------------------------------------

        corner_length = 18

        corners = [
            (panel_rect.left + 12, panel_rect.top + 12, 1, 1),
            (panel_rect.right - 12, panel_rect.top + 12, -1, 1),
            (panel_rect.left + 12, panel_rect.bottom - 12, 1, -1),
            (panel_rect.right - 12, panel_rect.bottom - 12, -1, -1)
        ]

        for x, y, dx, dy in corners:

            pygame.draw.line(
                surface, pale_gold,
                (x, y),
                (x + corner_length * dx, y),
                2
            )

            pygame.draw.line(
                surface, pale_gold,
                (x, y),
                (x, y + corner_length * dy),
                2
            )

        # ----------------------------------------------------
        # TITLE
        # ----------------------------------------------------

        title = self.title_font.render(
            "SETTINGS",
            True,
            pale_gold
        )

        surface.blit(
            title,
            title.get_rect(center=(320, 48))
        )

        # Decorative diamond

        pygame.draw.polygon(
            surface,
            gold,
            [(320, 75), (326, 81), (320, 87), (314, 81)]
        )

        pygame.draw.line(
            surface, gold,
            (115, 81), (302, 81), 1
        )

        pygame.draw.line(
            surface, gold,
            (338, 81), (525, 81), 1
        )

        # ----------------------------------------------------
        # MUSIC VOLUME
        # ----------------------------------------------------

        music_text = self.font.render(
            "MUSIC VOLUME",
            True,
            muted
        )

        surface.blit(
            music_text,
            music_text.get_rect(center=(320, 111))
        )

        pygame.draw.rect(
            surface,
            navy,
            self.music_slider.inflate(0, 8)
        )

        pygame.draw.rect(
            surface,
            dark_teal,
            self.music_slider
        )

        music_fill = pygame.Rect(
            self.music_slider.x,
            self.music_slider.y,
            int(self.slider_width * self.music_volume),
            self.slider_height
        )

        pygame.draw.rect(
            surface, teal, music_fill
        )

        music_knob = int(
            self.music_slider.x +
            self.slider_width * self.music_volume
        )

        pygame.draw.circle(
            surface, navy,
            (music_knob, self.music_slider.centery), 9
        )

        pygame.draw.circle(
            surface, pale_gold,
            (music_knob, self.music_slider.centery), 6
        )

        music_value = self.font.render(
            f"{int(self.music_volume * 100)}%",
            True,
            white
        )

        surface.blit(
            music_value,
            music_value.get_rect(
                midleft=(455, self.music_slider.centery)
            )
        )

        # ----------------------------------------------------
        # SOUND EFFECTS
        # ----------------------------------------------------

        sfx_text = self.font.render(
            "SOUND EFFECTS",
            True,
            muted
        )

        surface.blit(
            sfx_text,
            sfx_text.get_rect(center=(320, 184))
        )

        pygame.draw.rect(
            surface,
            navy,
            self.sfx_slider.inflate(0, 8)
        )

        pygame.draw.rect(
            surface,
            dark_teal,
            self.sfx_slider
        )

        sfx_fill = pygame.Rect(
            self.sfx_slider.x,
            self.sfx_slider.y,
            int(self.slider_width * self.sfx_volume),
            self.slider_height
        )

        pygame.draw.rect(
            surface, teal, sfx_fill
        )

        sfx_knob = int(
            self.sfx_slider.x +
            self.slider_width * self.sfx_volume
        )

        pygame.draw.circle(
            surface, navy,
            (sfx_knob, self.sfx_slider.centery), 9
        )

        pygame.draw.circle(
            surface, pale_gold,
            (sfx_knob, self.sfx_slider.centery), 6
        )

        sfx_value = self.font.render(
            f"{int(self.sfx_volume * 100)}%",
            True,
            white
        )

        surface.blit(
            sfx_value,
            sfx_value.get_rect(
                midleft=(455, self.sfx_slider.centery)
            )
        )

        # ----------------------------------------------------
        # BUTTON DIVIDER
        # ----------------------------------------------------

        pygame.draw.line(
            surface, gold,
            (110, 250), (530, 250), 1
        )

        # ----------------------------------------------------
        # RESUME BUTTON
        # ----------------------------------------------------

        mouse_pos = pygame.mouse.get_pos()

        resume_hover = self.resume_button.collidepoint(mouse_pos)

        pygame.draw.rect(
            surface,
            teal if resume_hover else dark_teal,
            self.resume_button
        )

        pygame.draw.rect(
            surface,
            pale_gold,
            self.resume_button,
            1
        )

        resume_text = self.font.render(
            "RESUME",
            True,
            white
        )

        surface.blit(
            resume_text,
            resume_text.get_rect(
                center=self.resume_button.center
            )
        )

        # ----------------------------------------------------
        # QUIT BUTTON
        # ----------------------------------------------------

        quit_hover = self.quit_button.collidepoint(mouse_pos)

        pygame.draw.rect(
            surface,
            bright_red if quit_hover else red,
            self.quit_button
        )

        pygame.draw.rect(
            surface,
            pale_gold,
            self.quit_button,
            1
        )

        quit_text = self.font.render(
            "QUIT GAME",
            True,
            white
        )

        surface.blit(
            quit_text,
            quit_text.get_rect(
                center=self.quit_button.center
            )
        )

        # ----------------------------------------------------
        # BOTTOM DECORATION
        # ----------------------------------------------------

        pygame.draw.circle(
            surface, gold, (320, 337), 3
        )


        # ========================================================
        # LOAD SETTINGS
        # ========================================================

    def load_settings(self):

        try:

            with open(self.settings_file, "r") as file:

                settings = json.load(file)

                self.music_volume = max(
                    0.0,
                    min(1.0, float(settings.get("music_volume", 0.30)))
                )

                self.sfx_volume = max(
                    0.0,
                    min(1.0, float(settings.get("sfx_volume", 1.0)))
                )

        except (FileNotFoundError, json.JSONDecodeError, ValueError, TypeError):

            print("No settings file found. Using defaults.")

    # ========================================================
    # SAVE SETTINGS
    # ========================================================

    def save_settings(self):

        settings = {
            "music_volume": self.music_volume,
            "sfx_volume": self.sfx_volume
        }

        with open(self.settings_file, "w") as file:

            json.dump(
                settings,
                file,
                indent=4
            )

    # ========================================================
    # HANDLE MENU EVENTS
    # ========================================================

    def handle_event(self, event, mouse_pos):

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                if self.resume_button.collidepoint(mouse_pos):
                    return "resume"

                elif self.quit_button.collidepoint(mouse_pos):
                    return "quit"

                elif self.music_slider.inflate(0, 20).collidepoint(mouse_pos):

                    self.dragging_slider = "music"
                    self.update_slider(mouse_pos[0])

                elif self.sfx_slider.inflate(0, 20).collidepoint(mouse_pos):

                    self.dragging_slider = "sfx"
                    self.update_slider(mouse_pos[0])

        elif event.type == pygame.MOUSEBUTTONUP:

            if event.button == 1:

                if self.dragging_slider is not None:

                    self.save_settings()

                self.dragging_slider = None

        elif event.type == pygame.MOUSEMOTION:

            if self.dragging_slider is not None:
                self.update_slider(mouse_pos[0])

        return None

    # ========================================================
    # UPDATE SLIDER VALUES
    # ========================================================

    def update_slider(self, mouse_x):

        if self.dragging_slider == "music":

            self.music_volume = max(
                0.0,
                min(1.0, (mouse_x - self.music_slider.x) / self.slider_width)
            )

        elif self.dragging_slider == "sfx":

            self.sfx_volume = max(
                0.0,
                min(1.0, (mouse_x - self.sfx_slider.x) / self.slider_width)
            )