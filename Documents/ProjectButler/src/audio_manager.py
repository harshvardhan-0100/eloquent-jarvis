
import time
from pathlib import Path
import pygame


class AudioManager:

    def __init__(self, volume=0.85):

        pygame.mixer.init()

        pygame.mixer.music.set_volume(volume)

    def play(self, file_path):

        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError(
                f"Audio file not found: {file_path}"
            )

        pygame.mixer.music.load(str(file_path))
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            time.sleep(0.1)

    def close(self):

        pygame.mixer.music.stop()
        pygame.mixer.quit()
