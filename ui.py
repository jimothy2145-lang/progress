import pygame
import sys

from settings import (
    GAME_WIDTH,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    BLACK,
    WHITE
)

from audio import play_sound

# ============================================================
# HUD
# ============================================================

def draw_hud(surface, player, font, coins):

    score_text = font.render(
        f"Score: {player.score}",
        True,
        WHITE
    )

    lives_text = font.render(
        f"Lives: {player.lives}",
        True,
        WHITE
    )

    coins_text = font.render(
        f"Coins: {len(coins)}",
        True,
        WHITE
    )

    surface.blit(
        score_text,
        (8, 8)
    )

    surface.blit(
        lives_text,
        (8, 24)
    )

    surface.blit(
        coins_text,
        (8, 40)
    )

# ============================================================
# GAME OVER SCREEN
# ============================================================

def game_over_screen(
    screen,
    game_surface,
    player,
    large_font,
    small_font,
    audio
):

    play_sound(
        audio,
        "death"
    )

    waiting = True

    while waiting:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                pygame.quit()

                sys.exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:

                    pygame.quit()

                    sys.exit()

                if event.key == pygame.K_r:

                    waiting = False

        game_surface.fill(BLACK)

        title = large_font.render(
            "GAME OVER",
            True,
            WHITE
        )

        score = small_font.render(
            f"Final Score: {player.score}",
            True,
            WHITE
        )

        restart = small_font.render(
            "Press R to Restart",
            True,
            WHITE
        )

        quit_text = small_font.render(
            "Press ESC to Quit",
            True,
            WHITE
        )

        game_surface.blit(
            title,
            title.get_rect(
                center=(
                    GAME_WIDTH // 2,
                    130
                )
            )
        )

        game_surface.blit(
            score,
            score.get_rect(
                center=(
                    GAME_WIDTH // 2,
                    180
                )
            )
        )

        game_surface.blit(
            restart,
            restart.get_rect(
                center=(
                    GAME_WIDTH // 2,
                    220
                )
            )
        )

        game_surface.blit(
            quit_text,
            quit_text.get_rect(
                center=(
                    GAME_WIDTH // 2,
                    250
                )
            )
        )

        pygame.transform.scale(
            game_surface,
            (SCREEN_WIDTH, SCREEN_HEIGHT),
            screen
        )

        pygame.display.flip()

    return

# ============================================================
# LEVEL COMPLETE SCREEN
# ============================================================

def level_complete_screen(
    screen,
    game_surface,
    player,
    large_font,
    small_font,
    audio
):

    play_sound(
        audio,
        "victory"
    )

    waiting = True

    while waiting:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:

                    return False

                if event.key == pygame.K_r:

                    return True

        game_surface.fill(BLACK)

        title = large_font.render(
            "LEVEL COMPLETE!",
            True,
            (100, 255, 100)
        )

        score = small_font.render(
            f"Final Score: {player.score}",
            True,
            WHITE
        )

        restart = small_font.render(
            "Press R to Play Again",
            True,
            WHITE
        )

        quit_text = small_font.render(
            "Press ESC to Quit",
            True,
            WHITE
        )

        game_surface.blit(
            title,
            title.get_rect(
                center=(GAME_WIDTH // 2, 130)
            )
        )

        game_surface.blit(
            score,
            score.get_rect(
                center=(GAME_WIDTH // 2, 180)
            )
        )

        game_surface.blit(
            restart,
            restart.get_rect(
                center=(GAME_WIDTH // 2, 220)
            )
        )

        game_surface.blit(
            quit_text,
            quit_text.get_rect(
                center=(GAME_WIDTH // 2, 250)
            )
        )

        pygame.transform.scale(
            game_surface,
            (SCREEN_WIDTH, SCREEN_HEIGHT),
            screen
        )

        pygame.display.flip()