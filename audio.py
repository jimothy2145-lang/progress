
import os
import pygame

from settings import ASSET_DIRECTORY


def load_audio():

    audio = {}

    audio_directory = os.path.join(
        ASSET_DIRECTORY,
        "audio"
    )

    # Background music
    music_path = os.path.join(
        audio_directory,
        "music.mp3"
    )

    if os.path.exists(music_path):
        audio["music"] = music_path
    else:
        audio["music"] = None
        print("Background music not found.")

    # Sound effects
    sound_files = {
        "jump": "jump.mp3",
        "coin": "coin.mp3",
        "damage": "damage.mp3",
        "death": "death.mp3",
        "victory": "victory.mp3"
    }

    for name, filename in sound_files.items():

        path = os.path.join(
            audio_directory,
            filename
        )

        if os.path.exists(path):

            try:
                audio[name] = pygame.mixer.Sound(path)

            except pygame.error:
                print(f"Could not load sound: {filename}")
                audio[name] = None

        else:
            audio[name] = None
            print(f"Sound not found: {filename}")

    return audio


def play_sound(audio, sound_name):

    sound = audio.get(sound_name)

    if sound is not None:
        sound.play()

def set_sfx_volume(audio, volume):

    for name, sound in audio.items():

        if isinstance(sound, pygame.mixer.Sound):

            sound.set_volume(volume)