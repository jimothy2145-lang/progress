
import pygame
import math
import random

from settings import GAME_WIDTH, GAME_HEIGHT, SCREEN_HEIGHT, SCREEN_WIDTH


class MainMenu:

    def __init__(self):

        self.title_font = pygame.font.SysFont(
            "Georgia",
            38,
            bold=True
        )

        self.subtitle_font = pygame.font.SysFont(
            "Georgia",
            14,
            italic=True
        )

        self.button_font = pygame.font.SysFont(
            "Arial",
            18,
            bold=True
        )

        # Colours
        self.sky = (7, 12, 22)
        self.dark_blue = (13, 24, 35)
        self.gold = (170, 145, 95)
        self.pale_gold = (220, 197, 145)
        self.white = (220, 220, 210)
        self.muted = (120, 130, 135)

        # Menu options
        self.options = [
            "START GAME",
            "SETTINGS",
            "EXTRAS",
            "QUIT GAME"
        ]

        self.buttons = []

        button_width = 220
        button_height = 42

        start_y = 190

        for i, option in enumerate(self.options):

            rect = pygame.Rect(
                GAME_WIDTH // 2 - button_width // 2,
                start_y + i * 48,
                button_width,
                button_height
            )

            self.buttons.append((option, rect))

        # Atmospheric ember particles
        self.embers = []

        for _ in range(45):

            self.embers.append({
                "x": random.randint(0, GAME_WIDTH),
                "y": random.randint(0, GAME_HEIGHT),
                "speed": random.uniform(8, 25),
                "size": random.choice([1, 2, 3])
            })

    # ========================================================
    # UPDATE
    # ========================================================

    def update(self, dt):

        for ember in self.embers:

            ember["y"] -= ember["speed"] * dt

            ember["x"] += math.sin(
                ember["y"] * 0.02
            ) * 5 * dt

            if ember["y"] < 0:

                ember["y"] = GAME_HEIGHT

                ember["x"] = random.randint(
                    0,
                    GAME_WIDTH
                )

    # ========================================================
    # DRAW BACKGROUND
    # ========================================================

    def draw_background(self, surface):

        surface.fill(self.sky)

        # Distant mountains
        pygame.draw.polygon(
            surface,
            (17, 27, 39),
            [
                (0, 210),
                (100, 115),
                (190, 205),
                (300, 105),
                (430, 215),
                (540, 135),
                (640, 220),
                (640, 360),
                (0, 360)
            ]
        )

        # Middle ground
        pygame.draw.polygon(
            surface,
            (12, 20, 29),
            [
                (0, 260),
                (120, 225),
                (230, 255),
                (370, 215),
                (500, 260),
                (640, 230),
                (640, 360),
                (0, 360)
            ]
        )

        # Ruined tower silhouette
        pygame.draw.rect(
            surface,
            (8, 14, 21),
            (470, 125, 42, 145)
        )

        pygame.draw.polygon(
            surface,
            (8, 14, 21),
            [
                (465, 125),
                (491, 90),
                (517, 125)
            ]
        )

        # Tower windows
        pygame.draw.rect(
            surface,
            (100, 73, 43),
            (485, 155, 7, 17)
        )

        pygame.draw.rect(
            surface,
            (100, 73, 43),
            (500, 155, 7, 17)
        )

        # Foreground
        pygame.draw.rect(
            surface,
            (8, 12, 18),
            (0, 285, GAME_WIDTH, 75)
        )

        # Foreground rocks
        pygame.draw.polygon(
            surface,
            (17, 22, 27),
            [
                (0, 300),
                (70, 280),
                (120, 310),
                (190, 295),
                (250, 320),
                (330, 290),
                (420, 310),
                (520, 280),
                (640, 310),
                (640, 360),
                (0, 360)
            ]
        )

        # Draw embers
        for ember in self.embers:

            pygame.draw.circle(
                surface,
                (180, 100, 48),
                (
                    int(ember["x"]),
                    int(ember["y"])
                ),
                ember["size"]
            )

    # ========================================================
    # DRAW MENU
    # ========================================================

    def draw(self, surface, mouse_pos):

        # MAIN MENU

        if self.state == "main_menu":

            mouse_pos = pygame.mouse.get_pos()

            mouse_pos = (
                int(mouse_pos[0] * GAME_WIDTH / SCREEN_WIDTH),
                int(mouse_pos[1] * GAME_HEIGHT / SCREEN_HEIGHT)
            )

            self.main_menu.draw(
                self.game_surface,
                mouse_pos
            )

            pygame.transform.scale(
                self.game_surface,
                (SCREEN_WIDTH, SCREEN_HEIGHT),
                self.screen
            )

            pygame.display.flip()

            return

        self.draw_background(surface)

        # Game title
        title = self.title_font.render(
            "THE LAST EMBER",
            True,
            self.pale_gold
        )

        surface.blit(
            title,
            title.get_rect(
                center=(GAME_WIDTH // 2, 75)
            )
        )

        # Decorative title divider
        pygame.draw.line(
            surface,
            self.gold,
            (180, 110),
            (460, 110),
            1
        )

        subtitle = self.subtitle_font.render(
            "Where all things return to ash.",
            True,
            self.muted
        )

        surface.blit(
            subtitle,
            subtitle.get_rect(
                center=(GAME_WIDTH // 2, 132)
            )
        )

        # Menu buttons

        for option, rect in self.buttons:

            # Mouse coordinates are converted
            # to game-surface coordinates in Game.
            hovered = rect.collidepoint(mouse_pos)

            background = (
                (37, 52, 57)
                if hovered
                else (14, 25, 35)
            )

            border = (
                self.pale_gold
                if hovered
                else self.gold
            )

            pygame.draw.rect(
                surface,
                background,
                rect
            )

            pygame.draw.rect(
                surface,
                border,
                rect,
                1
            )

            text = self.button_font.render(
                option,
                True,
                self.pale_gold if hovered else self.white
            )

            surface.blit(
                text,
                text.get_rect(center=rect.center)
            )

        # Footer
        footer = self.subtitle_font.render(
            "A WORLD LOST TO TIME",
            True,
            (75, 85, 90)
        )

        surface.blit(
            footer,
            footer.get_rect(
                center=(GAME_WIDTH // 2, 345)
            )
        )

    # ========================================================
    # HANDLE EVENTS
    # ========================================================

    def handle_event(self, event, mouse_pos):

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                for option, rect in self.buttons:

                    if rect.collidepoint(mouse_pos):

                        return option

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_RETURN:
                return "START GAME"

        return None
