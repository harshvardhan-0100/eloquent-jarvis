
from pathlib import Path
import time
import pygame

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Audio locations
ENGINE_SOUND = BASE_DIR / "audio" / "engine" / "911-start.wav"

MORNING_VOICE = (
    BASE_DIR / "audio" / "voice" /
    "morning" / "morning_01.mp3"
)

def play_audio(file_path):
    """Play an audio file and wait until playback finishes."""

    if not file_path.exists():
        raise FileNotFoundError(
            f"Audio file not found: {file_path}"
        )

    pygame.mixer.music.load(str(file_path))
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        time.sleep(0.1)


def main():
    pygame.mixer.init()

    try:
        print("Initializing Project Butler...")

        print("Playing engine startup...")
        play_audio(ENGINE_SOUND)

        time.sleep(0.5)

        print("Playing welcome message...")
        play_audio(MORNING_VOICE)

        print("Startup sequence complete.")

    finally:
        pygame.mixer.quit()


if __name__ == "__main__":
    main()
