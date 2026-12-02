
import pygame


class OpeningCutscene:

    def __init__(self, width, height):

        self.width = width
        self.height = height

        self.start_time = pygame.time.get_ticks()
        self.finished = False

        self.title_font = pygame.font.SysFont(
            "Arial", 48, bold=True
        )

        self.dialogue_font = pygame.font.SysFont(
            "Arial", 18
        )

        self.title = "THE LAST EMBER"
        self.dialogue = "Somewhere beyond the trees, a village waits."

    def update(self):

        elapsed = (pygame.time.get_ticks() - self.start_time) / 1000

        if elapsed >= 10.8:
            self.finished = True

    def draw(self, surface):

        elapsed = (pygame.time.get_ticks() - self.start_time) / 1000

        # ------------------------------------
        # FADE IN
        # ------------------------------------

        if elapsed < 1.5:

            alpha = int(255 * (1 - elapsed / 1.5))
            self.draw_black_overlay(surface, alpha)

        # ------------------------------------
        # SHOW THE WORLD
        # ------------------------------------

        elif elapsed < 3.5:

            pass

        # ------------------------------------
        # DIALOGUE
        # ------------------------------------

        elif elapsed < 6:

            self.draw_dialogue(surface)

        # ------------------------------------
        # FADE TO BLACK
        # ------------------------------------

        elif elapsed < 7.5:

            alpha = int(255 * ((elapsed - 6) / 1.5))
            self.draw_black_overlay(surface, alpha)

        # ------------------------------------
        # GAME TITLE
        # ------------------------------------

        elif elapsed < 9.3:

            self.draw_black_overlay(surface, 255)

            alpha = min(255, int((elapsed - 7.5) / 0.8 * 255))
            self.draw_title(surface, alpha)

        # ------------------------------------
        # FADE BACK INTO GAME
        # ------------------------------------

        elif elapsed < 10.8:

            progress = (elapsed - 9.3) / 1.5

            self.draw_black_overlay(
                surface,
                int(255 * (1 - progress))
            )

            self.draw_title(
                surface,
                int(255 * (1 - progress))
            )

    def draw_black_overlay(self, surface, alpha):

        overlay = pygame.Surface(
            (self.width, self.height)
        )

        overlay.fill((0, 0, 0))
        overlay.set_alpha(alpha)

        surface.blit(overlay, (0, 0))

    def draw_dialogue(self, surface):

        box = pygame.Rect(
            20,
            self.height - 75,
            self.width - 40,
            55
        )

        pygame.draw.rect(
            surface,
            (15, 15, 20),
            box
        )

        pygame.draw.rect(
            surface,
            (180, 160, 120),
            box,
            2
        )

        text = self.dialogue_font.render(
            self.dialogue,
            True,
            (230, 220, 200)
        )

        surface.blit(
            text,
            (box.x + 15, box.y + 17)
        )

    def draw_title(self, surface, alpha):

        title = self.title_font.render(
            self.title,
            True,
            (220, 190, 130)
        )

        title.set_alpha(alpha)

        rect = title.get_rect(
            center=(self.width // 2, self.height // 2)
        )

        surface.blit(title, rect)
