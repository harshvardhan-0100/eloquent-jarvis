
import time
from pathlib import Path

from personality import PersonalityEngine
from audio_manager import AudioManager


# Project root directory
ROOT = Path(__file__).resolve().parent.parent


def main():

    print("Project Butler initializing...")

    # Load configuration
    import json

    config_path = ROOT / "config" / "config.json"

    with open(config_path, "r", encoding="utf-8") as file:
        config = json.load(file)

    # Allow Windows to settle
    time.sleep(config["startup_delay"])

    # Initialize components
    personality = PersonalityEngine(ROOT)

    audio = AudioManager(
        volume=config["audio_volume"]
    )

    try:

        # Porsche startup sequence
        if config["engine_sound_enabled"]:

            engine_file = ROOT / config["engine_sound"]

            print("Engine startup initiated.")

            audio.play(engine_file)

        # Select contextual greeting
        if config["voice_enabled"]:

            message = personality.choose_message()

            print(f"Butler: {message['text']}")

            voice_file = ROOT / message["file"]

            audio.play(voice_file)

        print("Project Butler is ready.")

    finally:

        audio.close()


if __name__ == "__main__":
    main()
